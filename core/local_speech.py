"""Isolate the eSpeak NG native engine in a short-lived offline process."""
import ctypes as c
import sys
import wave
from pathlib import Path
import espeakng_loader as engine


def speak(text, lang, output):
    lib = engine.load_library()
    if lib is None:
        raise RuntimeError("eSpeak NG library unavailable")
    lib.espeak_Initialize.argtypes = [c.c_int, c.c_int, c.c_char_p, c.c_int]
    rate = lib.espeak_Initialize(2, 0, str(Path(engine.get_data_path()).parent).encode(), 0)
    if rate <= 0 or lib.espeak_SetVoiceByName(lang.encode()) != 0:
        raise RuntimeError("Local speech language unavailable")
    lib.espeak_SetParameter(1, 153, 0)
    frames = bytearray()

    @c.CFUNCTYPE(c.c_int, c.c_void_p, c.c_int, c.c_void_p)
    def collect(samples, count, events):
        if samples and count > 0:
            frames.extend(c.string_at(samples, count * 2))
        return 0

    lib.espeak_SetSynthCallback(collect)
    lib.espeak_Synth.argtypes = [c.c_char_p, c.c_size_t, c.c_uint, c.c_int, c.c_uint,
                                 c.c_uint, c.c_void_p, c.c_void_p]
    data = text.encode("utf8")
    result = lib.espeak_Synth(data, len(data)+1, 0, 1, 0, 1, None, None)
    lib.espeak_Synchronize()
    lib.espeak_Terminate()
    if result or not frames:
        raise RuntimeError("Local speech generation failed")
    with wave.open(output, "wb") as audio:
        audio.setparams((1, 2, rate, 0, "NONE", ""))
        audio.writeframes(frames)


if __name__ == "__main__":
    speak(sys.stdin.buffer.read().decode("utf8"), sys.argv[1], sys.argv[2])
