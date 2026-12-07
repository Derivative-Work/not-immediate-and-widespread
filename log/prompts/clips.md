# Clips: prompts and takes

Append-only: every clip, kept or rejected. LTX-2.3: `ltx-2.3-22b-distilled-fp8.safetensors`, text encoder `gemma_3_12B_it_fp4_mixed.safetensors`; 8 steps, CFG 1.0, euler_ancestral, linear_quadratic; 1280x704 at 30 fps; ComfyUI v0.42.1. Prompts verbatim in `log/prompts/clips/<id>.txt` (the camera sentence, then the clip's); the negative prompt in `config/clips.json`.

| Clip | Seed | Frames | First / last | Output | Seconds | When |
| --- | --- | --- | --- | --- | --- | --- |
| test_lab_loop | 541 | 161 | `comp_lab_s541.png` both | `assets/gen/clips/test_lab_loop/test_lab_loop_s541.mp4` | 54.3 | 2026-12-07T04:11:09-05:00 |
| test_lab_free | 541 | 161 | `comp_lab_s541.png` first | `assets/gen/clips/test_lab_free/test_lab_free_s541.mp4` | 63.4 | 2026-12-07T04:13:04-05:00 |
| test_lab_loop06 | 541 | 161 | `comp_lab_s541.png` both (last at 0.6) | `assets/gen/clips/test_lab_loop06/test_lab_loop06_s541.mp4` | 38.4 | 2026-12-07T04:13:42-05:00 |
