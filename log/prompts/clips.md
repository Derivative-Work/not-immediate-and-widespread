# Clips: prompts and takes

Append-only: every clip, kept or rejected. LTX-2.3: `ltx-2.3-22b-distilled-fp8.safetensors`, text encoder `gemma_3_12B_it_fp4_mixed.safetensors`; 8 steps, CFG 1.0, euler_ancestral, linear_quadratic; 1280x704 at 30 fps; ComfyUI v0.42.1. Prompts verbatim in `log/prompts/clips/<id>.txt` (the camera sentence, then the clip's); the negative prompt in `config/clips.json`.

| Clip | Seed | Frames | First / last | Output | Seconds | When |
| --- | --- | --- | --- | --- | --- | --- |
| test_lab_loop | 541 | 161 | `comp_lab_s541.png` both | `assets/gen/clips/test_lab_loop/test_lab_loop_s541.mp4` | 54.3 | 2026-12-07T04:11:09-05:00 |
| test_lab_free | 541 | 161 | `comp_lab_s541.png` first | `assets/gen/clips/test_lab_free/test_lab_free_s541.mp4` | 63.4 | 2026-12-07T04:13:04-05:00 |
| test_lab_loop06 | 541 | 161 | `comp_lab_s541.png` both (last at 0.6) | `assets/gen/clips/test_lab_loop06/test_lab_loop06_s541.mp4` | 38.4 | 2026-12-07T04:13:42-05:00 |
| lab_arrive | 541 | 161 | `comp_lab_s541.png`: last (at 1.0) | `assets/gen/clips/lab_arrive/lab_arrive_s541.mp4` | 49.8 | 2026-12-07T06:02:46-05:00 |
| mill_a | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6) | `assets/gen/clips/mill_a/mill_a_s541.mp4` | 72.4 | 2026-12-07T06:04:02-05:00 |
| mill_b | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6) | `assets/gen/clips/mill_b/mill_b_s541.mp4` | 66.3 | 2026-12-07T06:05:08-05:00 |
| mill_c | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6) | `assets/gen/clips/mill_c/mill_c_s541.mp4` | 63.3 | 2026-12-07T06:06:12-05:00 |
| mill_d | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6) | `assets/gen/clips/mill_d/mill_d_s541.mp4` | 63.3 | 2026-12-07T06:07:15-05:00 |
| mill_e | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6) | `assets/gen/clips/mill_e/mill_e_s541.mp4` | 64.3 | 2026-12-07T06:08:19-05:00 |
| mill_f | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6) | `assets/gen/clips/mill_f/mill_f_s541.mp4` | 63.3 | 2026-12-07T06:09:23-05:00 |
| mill_g | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6) | `assets/gen/clips/mill_g/mill_g_s541.mp4` | 64.3 | 2026-12-07T06:10:27-05:00 |
| mill_h | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6) | `assets/gen/clips/mill_h/mill_h_s541.mp4` | 63.7 | 2026-12-07T06:11:31-05:00 |
| min_arrive | 541 | 193 | `comp_ministry_v2_s541.png`: last (at 1.0) | `assets/gen/clips/min_arrive/min_arrive_s541.mp4` | 44.1 | 2026-12-07T06:12:15-05:00 |
| min_a | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.6) | `assets/gen/clips/min_a/min_a_s541.mp4` | 64.9 | 2026-12-07T06:13:20-05:00 |
| min_b | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.6) | `assets/gen/clips/min_b/min_b_s541.mp4` | 64.6 | 2026-12-07T06:14:24-05:00 |
| min_c | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.6) | `assets/gen/clips/min_c/min_c_s541.mp4` | 64.4 | 2026-12-07T06:15:29-05:00 |
| min_d | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.6) | `assets/gen/clips/min_d/min_d_s541.mp4` | 64.3 | 2026-12-07T06:16:33-05:00 |
| min_e | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.6) | `assets/gen/clips/min_e/min_e_s541.mp4` | 63.4 | 2026-12-07T06:17:36-05:00 |
| ab_mill_v1 | 541 | 161 | `comp_mill_s541.png`: first and last (at 0.6); negative v2 | `assets/gen/clips/ab_mill_v1/ab_mill_v1_s541.mp4` | 45.4 | 2026-12-07T06:19:33-05:00 |
| ab_min_v1 | 541 | 161 | `comp_ministry_v2_s541.png`: first and last (at 0.6); negative v2 | `assets/gen/clips/ab_min_v1/ab_min_v1_s541.mp4` | 39.3 | 2026-12-07T06:20:12-05:00 |
| ab_mill_v2 | 541 | 161 | `comp_mill_s541.png`: first and last (at 0.6), frame 80 (at 0.25); negative v2 | `assets/gen/clips/ab_mill_v2/ab_mill_v2_s541.mp4` | 40.6 | 2026-12-07T06:20:53-05:00 |
| ab_min_v2 | 541 | 161 | `comp_ministry_v2_s541.png`: first and last (at 0.6), frame 80 (at 0.25); negative v2 | `assets/gen/clips/ab_min_v2/ab_min_v2_s541.mp4` | 40.4 | 2026-12-07T06:21:33-05:00 |
| ab_mill_v3 | 541 | 161 | `comp_mill_s541_520_480_2270_1180_1600_640.png`: first and last (at 0.6); negative v2 | `assets/gen/clips/ab_mill_v3/ab_mill_v3_s541.mp4` | 44.6 | 2026-12-07T06:22:18-05:00 |
| ab_min_v3 | 541 | 161 | `comp_ministry_v2_s541_520_480_2270_1180_1600_640.png`: first and last (at 0.6); negative v2 | `assets/gen/clips/ab_min_v3/ab_min_v3_s541.mp4` | 44.6 | 2026-12-07T06:23:03-05:00 |
| ab_mill_v4 | 541 | 241 | `comp_mill_s541_520_480_2270_1180_1600_640.png`: first and last (at 0.6); negative v2 | `assets/gen/clips/ab_mill_v4/ab_mill_v4_s541.mp4` | 76.1 | 2026-12-07T06:24:19-05:00 |
| ab_min_v4 | 541 | 241 | `comp_ministry_v2_s541_520_480_2270_1180_1600_640.png`: first and last (at 0.6); negative v2 | `assets/gen/clips/ab_min_v4/ab_min_v4_s541.mp4` | 76.3 | 2026-12-07T06:25:35-05:00 |
| ab_mill_c1 | 541 | 161 | `comp_mill_s541.png`: first; negative v2 | `assets/gen/clips/ab_mill_c1/ab_mill_c1_s541.mp4` | 39.2 | 2026-12-07T06:30:22-05:00 |
| ab_min_c1 | 541 | 161 | `comp_ministry_v2_s541.png`: first; negative v2 | `assets/gen/clips/ab_min_c1/ab_min_c1_s541.mp4` | 33.4 | 2026-12-07T06:30:55-05:00 |
| ab_mill_c2 | 541 | 161 | `comp_mill_s541.png`: first and last (at 0.3); negative v2 | `assets/gen/clips/ab_mill_c2/ab_mill_c2_s541.mp4` | 37.6 | 2026-12-07T06:31:33-05:00 |
| ab_min_c2 | 541 | 161 | `comp_ministry_v2_s541.png`: first and last (at 0.3); negative v2 | `assets/gen/clips/ab_min_c2/ab_min_c2_s541.mp4` | 37.6 | 2026-12-07T06:32:11-05:00 |
| ab_mill_v5 | 541 | 161 | `comp_mill_s541.png`: first and last (at 0.6); negative v2 | `assets/gen/clips/ab_mill_v5/ab_mill_v5_s541.mp4` | 38.2 | 2026-12-07T06:32:49-05:00 |
| ab_min_v5 | 541 | 161 | `comp_ministry_v2_s541.png`: first and last (at 0.6); negative v2 | `assets/gen/clips/ab_min_v5/ab_min_v5_s541.mp4` | 38.2 | 2026-12-07T06:33:27-05:00 |
| ab_mill_h1 | 541 | 161 | `comp_mill_s541.png`: first and last (at 0.6); negative v2; hall held | `assets/gen/clips/ab_mill_h1/ab_mill_h1_s541.mp4` | 48.5 | 2026-12-07T06:38:10-05:00 |
| ab_min_h1 | 541 | 161 | `comp_ministry_v2_s541.png`: first and last (at 0.6); negative v2; hall held | `assets/gen/clips/ab_min_h1/ab_min_h1_s541.mp4` | 42.3 | 2026-12-07T06:38:52-05:00 |
| ab_mill_h2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.6); negative v2; hall held | `assets/gen/clips/ab_mill_h2/ab_mill_h2_s541.mp4` | 69.5 | 2026-12-07T06:40:01-05:00 |
| ab_min_h2 | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.6); negative v2; hall held | `assets/gen/clips/ab_min_h2/ab_min_h2_s541.mp4` | 69.5 | 2026-12-07T06:41:11-05:00 |
| ab_mill_h3 | 541 | 161 | `comp_mill_s541.png`: first; negative v2; hall held | `assets/gen/clips/ab_mill_h3/ab_mill_h3_s541.mp4` | 38.2 | 2026-12-07T06:41:49-05:00 |
