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
| mill_a2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_a2/mill_a2_s541.mp4` | 75.1 | 2026-12-07T06:47:06-05:00 |
| mill_b2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_b2/mill_b2_s541.mp4` | 66.1 | 2026-12-07T06:48:12-05:00 |
| mill_i2 | 541 | 161 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_i2/mill_i2_s541.mp4` | 43.1 | 2026-12-07T06:48:56-05:00 |
| mill_c2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_c2/mill_c2_s541.mp4` | 70.1 | 2026-12-07T06:50:06-05:00 |
| mill_d2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_d2/mill_d2_s541.mp4` | 66.1 | 2026-12-07T06:51:12-05:00 |
| mill_j2 | 541 | 161 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_j2/mill_j2_s541.mp4` | 43.1 | 2026-12-07T06:51:55-05:00 |
| mill_e2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_e2/mill_e2_s541.mp4` | 70.5 | 2026-12-07T06:53:05-05:00 |
| mill_f2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_f2/mill_f2_s541.mp4` | 67.1 | 2026-12-07T06:54:13-05:00 |
| mill_g2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_g2/mill_g2_s541.mp4` | 66.6 | 2026-12-07T06:55:19-05:00 |
| mill_h2 | 541 | 241 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_h2/mill_h2_s541.mp4` | 66.1 | 2026-12-07T06:56:25-05:00 |
| min_arrive2 | 541 | 193 | `comp_ministry_v2_s541.png`: last (at 1.0); negative v2; hall held | `assets/gen/clips/min_arrive2/min_arrive2_s541.mp4` | 49.1 | 2026-12-07T06:57:14-05:00 |
| min_a2 | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_a2/min_a2_s541.mp4` | 70.1 | 2026-12-07T06:58:25-05:00 |
| min_b2 | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_b2/min_b2_s541.mp4` | 65.4 | 2026-12-07T06:59:30-05:00 |
| min_c2 | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c2/min_c2_s541.mp4` | 66.1 | 2026-12-07T07:00:36-05:00 |
| min_d2 | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_d2/min_d2_s541.mp4` | 65.4 | 2026-12-07T07:01:42-05:00 |
| min_e2 | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_e2/min_e2_s541.mp4` | 66.1 | 2026-12-07T07:02:48-05:00 |
| min_f2 | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_f2/min_f2_s541.mp4` | 66.1 | 2026-12-07T07:03:54-05:00 |
| min_g2 | 541 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_g2/min_g2_s541.mp4` | 66.1 | 2026-12-07T07:05:00-05:00 |
| ex_a2 | 541 | 241 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_a2/ex_a2_s541.mp4` | 70.3 | 2026-12-07T07:06:10-05:00 |
| ex_b2 | 541 | 241 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_b2/ex_b2_s541.mp4` | 67.1 | 2026-12-07T07:07:17-05:00 |
| ex_c2 | 541 | 241 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_c2/ex_c2_s541.mp4` | 66.2 | 2026-12-07T07:08:24-05:00 |
| ex_d2 | 541 | 241 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_d2/ex_d2_s541.mp4` | 66.5 | 2026-12-07T07:09:30-05:00 |
| ex_e2 | 541 | 97 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_e2/ex_e2_s541.mp4` | 25.4 | 2026-12-07T07:09:56-05:00 |
| lab_a2 | 541 | 241 | `comp_lab_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/lab_a2/lab_a2_s541.mp4` | 71.2 | 2026-12-07T07:11:07-05:00 |
| lab_b2 | 541 | 241 | `comp_lab_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/lab_b2/lab_b2_s541.mp4` | 66.1 | 2026-12-07T07:12:13-05:00 |
| lab_c2 | 541 | 241 | `comp_lab_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/lab_c2/lab_c2_s541.mp4` | 66.1 | 2026-12-07T07:13:19-05:00 |
| lab_d2 | 541 | 241 | `comp_lab_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/lab_d2/lab_d2_s541.mp4` | 66.1 | 2026-12-07T07:14:25-05:00 |
| lab_e2 | 541 | 97 | `comp_lab_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/lab_e2/lab_e2_s541.mp4` | 24.3 | 2026-12-07T07:14:49-05:00 |
| co_a2 | 541 | 241 | `comp_company_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/co_a2/co_a2_s541.mp4` | 70.1 | 2026-12-07T07:16:00-05:00 |
| co_b2 | 541 | 241 | `comp_company_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/co_b2/co_b2_s541.mp4` | 66.1 | 2026-12-07T07:17:06-05:00 |
| co_c2 | 541 | 241 | `comp_company_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/co_c2/co_c2_s541.mp4` | 66.1 | 2026-12-07T07:18:12-05:00 |
| co_sm2 | 541 | 289 | `comp_company_s541.png`: first; negative v2; hall held | `assets/gen/clips/co_sm2/co_sm2_s541.mp4` | 80.1 | 2026-12-07T07:19:32-05:00 |
| ex_a2 | 542 | 241 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_a2/ex_a2_s542.mp4` | 77.1 | 2026-12-07T07:27:53-05:00 |
| ex_a2 | 543 | 241 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_a2/ex_a2_s543.mp4` | 64.1 | 2026-12-07T07:28:57-05:00 |
| ex_b2 | 542 | 241 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_b2/ex_b2_s542.mp4` | 66.1 | 2026-12-07T07:30:03-05:00 |
| ex_b2 | 543 | 241 | `comp_exchange_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/ex_b2/ex_b2_s543.mp4` | 64.1 | 2026-12-07T07:31:08-05:00 |
| min_c2 | 542 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c2/min_c2_s542.mp4` | 76.2 | 2026-12-07T08:55:55-05:00 |
| min_c2 | 543 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c2/min_c2_s543.mp4` | 64.1 | 2026-12-07T08:56:59-05:00 |
| min_c2 | 544 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c2/min_c2_s544.mp4` | 64.1 | 2026-12-07T08:58:03-05:00 |
| min_c2 | 545 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c2/min_c2_s545.mp4` | 64.4 | 2026-12-07T08:59:08-05:00 |
| min_c3 | 542 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c3/min_c3_s542.mp4` | 82.7 | 2026-12-07T09:00:31-05:00 |
| min_c3 | 543 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c3/min_c3_s543.mp4` | 64.2 | 2026-12-07T09:01:35-05:00 |
| min_c3 | 544 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c3/min_c3_s544.mp4` | 64.2 | 2026-12-07T09:02:39-05:00 |
| min_c3 | 545 | 241 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c3/min_c3_s545.mp4` | 64.2 | 2026-12-07T09:03:43-05:00 |
| min_c4 | 542 | 97 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c4/min_c4_s542.mp4` | 41.5 | 2026-12-07T09:09:47-05:00 |
| min_c4 | 543 | 97 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c4/min_c4_s543.mp4` | 20.5 | 2026-12-07T09:10:07-05:00 |
| min_c4 | 544 | 97 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c4/min_c4_s544.mp4` | 21.1 | 2026-12-07T09:10:28-05:00 |
| min_c4 | 545 | 97 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c4/min_c4_s545.mp4` | 21.1 | 2026-12-07T09:10:49-05:00 |
| min_c5 | 542 | 129 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c5/min_c5_s542.mp4` | 41.2 | 2026-12-07T09:11:30-05:00 |
| min_c5 | 543 | 129 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c5/min_c5_s543.mp4` | 28.5 | 2026-12-07T09:11:59-05:00 |
| min_c5 | 544 | 129 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c5/min_c5_s544.mp4` | 29.1 | 2026-12-07T09:12:28-05:00 |
| min_c5 | 545 | 129 | `comp_ministry_v2_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c5/min_c5_s545.mp4` | 29.1 | 2026-12-07T09:12:57-05:00 |
| min_swap | 542 | 241 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap/min_swap_s542.mp4` | 79.1 | 2026-12-07T10:17:10-05:00 |
| min_swap | 543 | 241 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap/min_swap_s543.mp4` | 64.1 | 2026-12-07T10:18:14-05:00 |
| min_swap | 544 | 241 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap/min_swap_s544.mp4` | 64.1 | 2026-12-07T10:19:18-05:00 |
| min_swap | 545 | 241 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap/min_swap_s545.mp4` | 65.1 | 2026-12-07T10:20:23-05:00 |
| min_c4p | 542 | 97 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c4p/min_c4p_s542.mp4` | 25.1 | 2026-12-07T10:20:48-05:00 |
| min_c4p | 543 | 97 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c4p/min_c4p_s543.mp4` | 21.1 | 2026-12-07T10:21:09-05:00 |
| min_c4p | 544 | 97 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c4p/min_c4p_s544.mp4` | 21.1 | 2026-12-07T10:21:30-05:00 |
| min_c4p | 545 | 97 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c4p/min_c4p_s545.mp4` | 21.1 | 2026-12-07T10:21:51-05:00 |
| min_c5p | 542 | 129 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c5p/min_c5p_s542.mp4` | 33.4 | 2026-12-07T10:22:25-05:00 |
| min_c5p | 543 | 129 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c5p/min_c5p_s543.mp4` | 30.1 | 2026-12-07T10:22:55-05:00 |
| min_c5p | 544 | 129 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c5p/min_c5p_s544.mp4` | 29.3 | 2026-12-07T10:23:24-05:00 |
| min_c5p | 545 | 129 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_c5p/min_c5p_s545.mp4` | 30.1 | 2026-12-07T10:23:54-05:00 |
| min_d2p | 542 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_d2p/min_d2p_s542.mp4` | 83.8 | 2026-12-07T10:25:18-05:00 |
| min_d2p | 543 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_d2p/min_d2p_s543.mp4` | 65.1 | 2026-12-07T10:26:23-05:00 |
| min_d2p | 544 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_d2p/min_d2p_s544.mp4` | 65.1 | 2026-12-07T10:27:28-05:00 |
| min_d2p | 545 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_d2p/min_d2p_s545.mp4` | 65.1 | 2026-12-07T10:28:34-05:00 |
| min_e2p | 542 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_e2p/min_e2p_s542.mp4` | 66.6 | 2026-12-07T10:29:40-05:00 |
| min_e2p | 543 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_e2p/min_e2p_s543.mp4` | 64.4 | 2026-12-07T10:30:45-05:00 |
| min_e2p | 544 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_e2p/min_e2p_s544.mp4` | 65.2 | 2026-12-07T10:31:50-05:00 |
| min_e2p | 545 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_e2p/min_e2p_s545.mp4` | 65.1 | 2026-12-07T10:32:55-05:00 |
| min_f2p | 542 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_f2p/min_f2p_s542.mp4` | 67.1 | 2026-12-07T10:34:02-05:00 |
| min_f2p | 543 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_f2p/min_f2p_s543.mp4` | 64.6 | 2026-12-07T10:35:07-05:00 |
| min_f2p | 544 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_f2p/min_f2p_s544.mp4` | 65.1 | 2026-12-07T10:36:12-05:00 |
| min_f2p | 545 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_f2p/min_f2p_s545.mp4` | 65.2 | 2026-12-07T10:37:17-05:00 |
| min_g2p | 542 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_g2p/min_g2p_s542.mp4` | 67.2 | 2026-12-07T10:38:24-05:00 |
| min_g2p | 543 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_g2p/min_g2p_s543.mp4` | 64.6 | 2026-12-07T10:39:29-05:00 |
| min_g2p | 544 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_g2p/min_g2p_s544.mp4` | 65.1 | 2026-12-07T10:40:34-05:00 |
| min_g2p | 545 | 241 | `comp_ministry_after_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/min_g2p/min_g2p_s545.mp4` | 65.1 | 2026-12-07T10:41:39-05:00 |
| min_swap2 | 542 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap2/min_swap2_s542.mp4` | 85.3 | 2026-12-07T14:04:54-05:00 |
| min_swap2 | 543 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap2/min_swap2_s543.mp4` | 71.7 | 2026-12-07T14:06:06-05:00 |
| min_swap2 | 544 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap2/min_swap2_s544.mp4` | 71.2 | 2026-12-07T14:07:17-05:00 |
| min_swap2 | 545 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap2/min_swap2_s545.mp4` | 70.1 | 2026-12-07T14:08:27-05:00 |
| min_swap3 | 546 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap3/min_swap3_s546.mp4` | 81.2 | 2026-12-07T14:13:06-05:00 |
| min_swap3 | 547 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap3/min_swap3_s547.mp4` | 71.3 | 2026-12-07T14:14:17-05:00 |
| min_swap3 | 548 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap3/min_swap3_s548.mp4` | 70.2 | 2026-12-07T14:15:27-05:00 |
| min_swap3 | 549 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap3/min_swap3_s549.mp4` | 71.2 | 2026-12-07T14:16:38-05:00 |
| min_swap4 | 550 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap4/min_swap4_s550.mp4` | 95.0 | 2026-12-07T14:21:51-05:00 |
| min_swap4 | 551 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap4/min_swap4_s551.mp4` | 70.2 | 2026-12-07T14:23:01-05:00 |
| min_swap4 | 552 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap4/min_swap4_s552.mp4` | 70.2 | 2026-12-07T14:24:11-05:00 |
| min_swap4 | 553 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap4/min_swap4_s553.mp4` | 70.3 | 2026-12-07T14:25:22-05:00 |
| min_swap4 | 554 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap4/min_swap4_s554.mp4` | 70.1 | 2026-12-07T14:26:32-05:00 |
| min_swap4 | 555 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap4/min_swap4_s555.mp4` | 70.1 | 2026-12-07T14:27:42-05:00 |
| min_swap4 | 556 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap4/min_swap4_s556.mp4` | 70.2 | 2026-12-07T14:28:52-05:00 |
| min_swap4 | 557 | 257 | `comp_ministry_v2_s541.png`: first; last `comp_ministry_after_s541.png` (at 0.6); negative v2; hall held | `assets/gen/clips/min_swap4/min_swap4_s557.mp4` | 70.1 | 2026-12-07T14:30:02-05:00 |
| mill_ov | 541 | 209 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_ov/mill_ov_s541.mp4` | 65.5 | 2026-12-07T22:50:34-05:00 |
| mill_ov | 542 | 209 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_ov/mill_ov_s542.mp4` | 52.4 | 2026-12-07T22:51:27-05:00 |
| mill_ov | 543 | 209 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_ov/mill_ov_s543.mp4` | 52.4 | 2026-12-07T22:52:19-05:00 |
| mill_ov | 544 | 209 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held | `assets/gen/clips/mill_ov/mill_ov_s544.mp4` | 53.1 | 2026-12-07T22:53:12-05:00 |
| mill_ov_av | 541 | 209 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held; audio: the song from 0.0 s, frozen (A2V) | `assets/gen/clips/mill_ov_av/mill_ov_av_s541.mp4` | 53.1 | 2026-12-07T22:54:05-05:00 |
| mill_ov_av | 542 | 209 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held; audio: the song from 0.0 s, frozen (A2V) | `assets/gen/clips/mill_ov_av/mill_ov_av_s542.mp4` | 53.1 | 2026-12-07T22:54:58-05:00 |
| mill_ov_av | 543 | 209 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held; audio: the song from 0.0 s, frozen (A2V) | `assets/gen/clips/mill_ov_av/mill_ov_av_s543.mp4` | 53.1 | 2026-12-07T22:55:52-05:00 |
| mill_ov_av | 544 | 209 | `comp_mill_s541.png`: first and last (at 0.45); negative v2; hall held; audio: the song from 0.0 s, frozen (A2V) | `assets/gen/clips/mill_ov_av/mill_ov_av_s544.mp4` | 53.1 | 2026-12-07T22:56:45-05:00 |
