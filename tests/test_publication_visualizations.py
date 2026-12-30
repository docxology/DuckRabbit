"""Real-array and raster oracles for publication timing and spectral displays."""

import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
import pytest

from duckrabbit.artifacts import AudioBuffer, AudiovisualTimeline, ImageFrame, VideoSequence
from duckrabbit.canonical import canonical_digest
from duckrabbit.metrics import measure_artifact
from duckrabbit.parameters import FrameRate, SampleRate, SyncOffsetMs
from duckrabbit.publication import (
    ACCENT,
    CANVAS,
    GREEN,
    RED,
    _audio,
    _audio_spectrum,
    _audio_waveform,
    _audiovisual,
    _draw_waveform,
    _draw_audiovisual_traces,
    _draw_spectrum,
    _generate,
    _write_json,
)


@pytest.mark.parametrize("offset_ms", [0.0, 100.0, -100.0])
def test_frame_holds_and_stereo_audio_use_actual_shared_clock_pixels(offset_ms: float) -> None:
    frames = tuple(ImageFrame(np.full((2, 2), value, dtype=np.float32)) for value in (0, 0, 0, 1, 0, 0))
    samples = np.zeros((600, 2), dtype=np.float32)
    samples[300, 1] = 1.0
    artifact = AudiovisualTimeline(
        AudioBuffer(samples, SampleRate(1200)),
        VideoSequence(frames, FrameRate(12)),
        sync_offset=SyncOffsetMs(offset_ms),
    )
    image = Image.new("RGB", (1201, 301), CANVAS)
    traces = _draw_audiovisual_traces(ImageDraw.Draw(image), artifact, (0, 10, 1200, 110), (0, 180, 1200, 280))
    duration = 0.5 + abs(offset_ms) / 1000
    video_start = max(0.0, -offset_ms / 1000)
    audio_start = max(0.0, offset_ms / 1000)
    flash_x = int(1200 * (video_start + 0.25) / duration)
    flash_end_x = int(1200 * (video_start + 4 / 12) / duration)
    audio_x = int(1200 * (audio_start + 0.25) / duration)
    assert image.getpixel((flash_x, 60)) == RED
    assert image.getpixel(((flash_x + flash_end_x) // 2, 10)) == RED
    assert image.getpixel((flash_x - 5, 60)) == CANVAS
    assert image.getpixel((flash_end_x + 5, 10)) == CANVAS
    assert image.getpixel((audio_x, 230)) == ACCENT
    assert traces["duration_seconds"] == pytest.approx(duration)
    np.testing.assert_allclose(traces["video"]["timestamps_seconds"], video_start + np.repeat(np.arange(7) / 12, 2)[1:-1])
    np.testing.assert_array_equal(traces["video"]["values"], np.repeat((0, 0, 0, 1, 0, 0), 2))
    np.testing.assert_allclose(traces["audio"]["timestamps_seconds"], audio_start + np.arange(600) / 1200)
    np.testing.assert_array_equal(traces["audio"]["values"], np.mean(np.abs(samples), axis=1))


def test_waveform_terminal_bin_preserves_channel_extrema_without_extending_past_audio() -> None:
    samples = np.zeros((1000, 2), dtype=np.float32)
    samples[-1, 1] = 1.0
    waveform = _audio_waveform(AudioBuffer(samples, SampleRate(1000)))
    starts = np.asarray(waveform["bin_start_samples"])
    stops = np.asarray(waveform["bin_stop_samples_exclusive"])
    assert starts[-1] <= 999 < stops[-1] == 1000
    assert waveform["channel_indices"] == [0, 1]
    np.testing.assert_array_equal(waveform["minimum"][-1], np.min(samples[starts[-1]:stops[-1]], axis=0))
    np.testing.assert_array_equal(waveform["maximum"][-1], [0.0, 1.0])
    image = Image.new("RGB", (2201, 201), CANVAS)
    _draw_waveform(ImageDraw.Draw(image), waveform, (0, 0, 2200, 200),
                   channel=1, color=RED, x_range=(0.0, 1.1))
    pixels = np.asarray(image)
    assert np.any(np.all(pixels[:50, 1900:2002] == RED, axis=2))
    assert not np.any(np.all(pixels[:, 2002:] == RED, axis=2))


def test_narrow_high_harmonic_survives_aggregation_and_is_drawn_at_its_frequency() -> None:
    sample_rate = 8192
    timestamps = np.arange(sample_rate) / sample_rate
    samples = 0.3 * np.sin(2 * np.pi * 257 * timestamps) + 0.6 * np.sin(2 * np.pi * 3001 * timestamps)
    artifact = AudioBuffer(samples, SampleRate(sample_rate))
    spectrum = _audio_spectrum(artifact)
    edges = spectrum["band_edges_hz"]
    frequencies = np.fft.rfftfreq(sample_rate, 1 / sample_rate)
    magnitudes = np.abs(np.fft.rfft(artifact.samples[:, 0])) / sample_rate
    expected = np.array([
        np.max(magnitudes[(frequencies >= low) & ((frequencies < high) if index < 47 else (frequencies <= high))], initial=0.0)
        for index, (low, high) in enumerate(zip(edges[:-1], edges[1:], strict=True))
    ])
    np.testing.assert_allclose(spectrum["band_values"], expected)
    np.testing.assert_allclose(spectrum["plotted_values"], expected / np.max(expected))
    low_band = np.searchsorted(edges, 257, side="right") - 1
    high_band = np.searchsorted(edges, 3001, side="right") - 1
    assert spectrum["band_values"][low_band] == pytest.approx(0.15, abs=1e-6)
    assert spectrum["band_values"][high_band] == pytest.approx(0.3, abs=1e-6)
    assert edges[0] == 0 and edges[-1] == sample_rate / 2
    image = Image.new("RGB", (481, 101), CANVAS)
    _draw_spectrum(ImageDraw.Draw(image), spectrum, (0, 0, 480, 100))
    assert image.getpixel((high_band * 10 + 5, 1)) == GREEN
    assert image.getpixel((low_band * 10 + 5, 55)) == GREEN
    assert image.getpixel((low_band * 10 + 5, 40)) == CANVAS


def test_antiphase_and_right_only_stereo_are_not_cancelled_or_ignored() -> None:
    timestamps = np.arange(4096) / 4096
    tone = 0.8 * np.sin(2 * np.pi * 1501 * timestamps)
    antiphase = AudioBuffer(np.column_stack((tone, -tone)), SampleRate(4096))
    right_only = AudioBuffer(np.column_stack((np.zeros_like(tone), tone)), SampleRate(4096))
    antiphase_spectrum = _audio_spectrum(antiphase)
    right_spectrum = _audio_spectrum(right_only)
    assert max(antiphase_spectrum["band_values"]) == pytest.approx(0.4, abs=1e-6)
    np.testing.assert_allclose(right_spectrum["band_values"], antiphase_spectrum["band_values"] / 2)
    assert right_spectrum["channel_indices"] == [0, 1]
    assert "per-channel" in right_spectrum["channel_rule"]
    assert right_spectrum["window"] == "rectangular (unwindowed)"


@pytest.mark.parametrize("sample_count", [1, 3, 1000, 1001])
def test_spectral_bands_include_dc_nyquist_and_empty_bands(sample_count: int) -> None:
    artifact = AudioBuffer(np.full(sample_count, 0.5), SampleRate(2000))
    spectrum = _audio_spectrum(artifact)
    assert len(spectrum["band_values"]) == 48
    assert spectrum["band_values"][0] == pytest.approx(0.5)
    assert np.isfinite(spectrum["plotted_values"]).all()
    if sample_count == 1000:
        nyquist = AudioBuffer(0.5 * (-1.0) ** np.arange(sample_count), SampleRate(2000))
        assert _audio_spectrum(nyquist)["band_values"][-1] == pytest.approx(0.5)
    silence = _audio_spectrum(AudioBuffer(np.zeros(sample_count), SampleRate(2000)))
    np.testing.assert_array_equal(silence["plotted_values"], np.zeros(48))


def test_default_audiovisual_render_and_serialized_trace_agree(tmp_path: Path) -> None:
    path = tmp_path / "timeline.png"
    digest, payload = _audiovisual(path)
    artifact = _generate("audiovisual.sound_induced_flash")
    assert payload["canonical_digest"] == canonical_digest(artifact)
    assert digest == hashlib.sha256(path.read_bytes()).hexdigest()
    _write_json(tmp_path / "timeline.json", payload)
    saved = json.loads((tmp_path / "timeline.json").read_text())
    video = saved["plotted_traces"]["video"]
    np.testing.assert_allclose(video["timestamps_seconds"], np.repeat(np.arange(7) / 12, 2)[1:-1])
    assert video["timestamps_seconds"][6] == 0.25
    with Image.open(path) as image:
        assert image.getpixel((950, 250)) == RED
        assert image.getpixel((1090, 145)) == RED
        assert image.getpixel((900, 250)) != RED
    audio = saved["plotted_traces"]["audio"]
    np.testing.assert_allclose(audio["timestamps_seconds"], np.arange(artifact.audio.sample_count) / artifact.audio.sample_rate.value)
    np.testing.assert_array_equal(audio["values"], np.mean(np.abs(artifact.audio.samples), axis=1))


def test_audio_source_envelopes_preserve_each_channels_actual_sample_extrema(tmp_path: Path) -> None:
    path = tmp_path / "audio.png"
    _, payload = _audio(path)
    _write_json(tmp_path / "audio.json", payload)
    saved = json.loads((tmp_path / "audio.json").read_text())
    for record in saved["signals"]:
        artifact = _generate(record["illusion_id"])
        assert record["canonical_digest"] == canonical_digest(artifact)
        waveform = record["waveform"]
        starts = np.asarray(waveform["bin_start_samples"])
        stops = np.asarray(waveform["bin_stop_samples_exclusive"])
        assert starts[0] == 0 and stops[-1] == artifact.sample_count
        np.testing.assert_array_equal(starts[1:], stops[:-1])
        assert np.all(stops > starts)
        for index, (start, stop) in enumerate(zip(starts, stops, strict=True)):
            np.testing.assert_array_equal(waveform["minimum"][index], np.min(artifact.samples[start:stop], axis=0))
            np.testing.assert_array_equal(waveform["maximum"][index], np.max(artifact.samples[start:stop], axis=0))


def test_centroid_definition_matches_unchanged_mean_channel_magnitude_metric() -> None:
    timestamps = np.arange(4000) / 4000
    samples = np.column_stack((0.6 * np.sin(2 * np.pi * 100 * timestamps), 0.3 * np.sin(2 * np.pi * 900 * timestamps)))
    artifact = AudioBuffer(samples, SampleRate(4000))
    magnitudes = np.mean(np.abs(np.fft.rfft(artifact.samples, axis=0)), axis=1)
    frequencies = np.fft.rfftfreq(4000, 1 / 4000)
    expected = np.sum(frequencies * magnitudes) / np.sum(magnitudes)
    assert measure_artifact(artifact).to_dict()["values"]["spectral_centroid_hz"] == pytest.approx(expected)
    energy_weighted = np.sum(frequencies * magnitudes ** 2) / np.sum(magnitudes ** 2)
    assert abs(expected - energy_weighted) > 100


def test_publication_spectral_precision_preserves_input_and_small_bands() -> None:
    from duckrabbit.publication import _published_metrics, _published_spectrum

    artifact = _generate("audio.shepard_tone")
    original = measure_artifact(artifact)
    published = _published_metrics(original.to_dict())
    for record in published["records"]:
        key = record["name"]
        raw = original.record(key).value
        if key in {"spectral_centroid_hz", "spectral_bandwidth_hz"}:
            assert record["value"] == published["values"][key] == round(raw, 10)
        else:
            assert record["value"] == raw
    spectrum = _audio_spectrum(artifact)
    result = _published_spectrum(spectrum)
    for key in ("band_values", "plotted_values"):
        assert result[key] == [round(float(x), 14) for x in spectrum[key]]
        assert all(y > 0 for x, y in zip(spectrum[key], result[key], strict=True) if x > 1e-11)
    assert result["normalization_scale"] == round(spectrum["normalization_scale"], 14)
    assert canonical_digest(artifact) == canonical_digest(_generate("audio.shepard_tone"))


def test_observer_publication_precision_is_limited_to_derived_values() -> None:
    from duckrabbit.publication import _publish_observer_values
    from duckrabbit.synthetic_psychophysics import default_duck_rabbit_diagnostic

    diagnostic = default_duck_rabbit_diagnostic()
    raw = diagnostic.to_dict()
    exported = diagnostic.to_dict()
    _publish_observer_values(exported)
    assert exported != raw
    assert exported["model"] == raw["model"]
    assert exported["extracted_features"] == raw["extracted_features"]
    assert exported["summary"]["human_data"] is False
    for group in (exported, *exported["variants"]):
        for point in group["points"]:
            for key in ("score_reference", "score_comparison", "score_delta", "probability_comparison"):
                value = point["prediction"][key]
                assert value == round(value, 12)
        for key in ("probability_min", "probability_max", "probability_mean"):
            assert group["summary"][key] == round(group["summary"][key], 12)
    assert raw == diagnostic.to_dict()
