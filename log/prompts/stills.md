# Stills: prompts and takes

Append-only: every still, kept or rejected. Picks are in `config/picks.json`; reasons in the production log.

FLUX.2 [dev]: model `flux2_dev_fp8mixed.safetensors`, text encoder `mistral_3_small_flux2_fp4_mixed.safetensors`, VAE `flux2-vae.safetensors`; 28 steps, euler, guidance 4.0; ComfyUI v0.42.1. No negative prompt (FLUX.2 [dev] is guidance-distilled). Prompts verbatim in `log/prompts/stills/<item>.txt`; seeds from `config/seeds.json`.

| Item | Seed | Size | Output | Seconds | When |
| --- | --- | --- | --- | --- | --- |
| plate_closed | 541 | 2560×1440 | `assets/gen/stills/plate_closed/plate_closed_s541.png` | 136.9 | 2026-12-07T01:39:49-05:00 |
| plate_closed | 542 | 2560×1440 | `assets/gen/stills/plate_closed/plate_closed_s542.png` | 113.3 | 2026-12-07T01:41:42-05:00 |
| plate_closed | 543 | 2560×1440 | `assets/gen/stills/plate_closed/plate_closed_s543.png` | 112.5 | 2026-12-07T01:43:35-05:00 |
| plate_closed | 544 | 2560×1440 | `assets/gen/stills/plate_closed/plate_closed_s544.png` | 116.6 | 2026-12-07T01:45:32-05:00 |
| flat_mill | 541 | 1792×1024 | `assets/gen/stills/flat_mill/flat_mill_s541.png` | 44.2 | 2026-12-07T01:46:16-05:00 |
| flat_mill | 542 | 1792×1024 | `assets/gen/stills/flat_mill/flat_mill_s542.png` | 42.1 | 2026-12-07T01:46:58-05:00 |
| flat_ministry | 541 | 1792×1024 | `assets/gen/stills/flat_ministry/flat_ministry_s541.png` | 43.1 | 2026-12-07T01:47:41-05:00 |
| flat_ministry | 542 | 1792×1024 | `assets/gen/stills/flat_ministry/flat_ministry_s542.png` | 42.3 | 2026-12-07T01:48:23-05:00 |
| flat_exchange | 541 | 1792×1024 | `assets/gen/stills/flat_exchange/flat_exchange_s541.png` | 44.1 | 2026-12-07T01:49:07-05:00 |
| flat_exchange | 542 | 1792×1024 | `assets/gen/stills/flat_exchange/flat_exchange_s542.png` | 42.3 | 2026-12-07T01:49:50-05:00 |
| flat_lab | 541 | 1792×1024 | `assets/gen/stills/flat_lab/flat_lab_s541.png` | 43.1 | 2026-12-07T01:50:33-05:00 |
| flat_lab | 542 | 1792×1024 | `assets/gen/stills/flat_lab/flat_lab_s542.png` | 42.2 | 2026-12-07T01:51:15-05:00 |
| prop_planet | 541 | 1024×1024 | `assets/gen/stills/prop_planet/prop_planet_s541.png` | 25.0 | 2026-12-07T01:51:40-05:00 |
| prop_planet | 542 | 1024×1024 | `assets/gen/stills/prop_planet/prop_planet_s542.png` | 23.3 | 2026-12-07T01:52:03-05:00 |
| prop_box | 541 | 1024×1024 | `assets/gen/stills/prop_box/prop_box_s541.png` | 24.2 | 2026-12-07T01:52:28-05:00 |
| prop_box | 542 | 1024×1024 | `assets/gen/stills/prop_box/prop_box_s542.png` | 24.0 | 2026-12-07T01:52:52-05:00 |
| prop_padlocks | 541 | 1024×1024 | `assets/gen/stills/prop_padlocks/prop_padlocks_s541.png` | 25.1 | 2026-12-07T01:53:17-05:00 |
| prop_padlocks | 542 | 1024×1024 | `assets/gen/stills/prop_padlocks/prop_padlocks_s542.png` | 23.3 | 2026-12-07T01:53:40-05:00 |
| prop_trunk | 541 | 1024×1024 | `assets/gen/stills/prop_trunk/prop_trunk_s541.png` | 25.1 | 2026-12-07T01:54:05-05:00 |
| prop_trunk | 542 | 1024×1024 | `assets/gen/stills/prop_trunk/prop_trunk_s542.png` | 23.3 | 2026-12-07T01:54:29-05:00 |
| prop_banner | 541 | 1536×1024 | `assets/gen/stills/prop_banner/prop_banner_s541.png` | 37.0 | 2026-12-07T01:55:06-05:00 |
| prop_banner | 542 | 1536×1024 | `assets/gen/stills/prop_banner/prop_banner_s542.png` | 36.1 | 2026-12-07T01:55:42-05:00 |
| prop_price_tags | 541 | 1024×1024 | `assets/gen/stills/prop_price_tags/prop_price_tags_s541.png` | 25.0 | 2026-12-07T01:56:07-05:00 |
| prop_price_tags | 542 | 1024×1024 | `assets/gen/stills/prop_price_tags/prop_price_tags_s542.png` | 23.3 | 2026-12-07T01:56:30-05:00 |
| prop_scroll | 541 | 1536×1024 | `assets/gen/stills/prop_scroll/prop_scroll_s541.png` | 37.1 | 2026-12-07T01:57:07-05:00 |
| prop_scroll | 542 | 1536×1024 | `assets/gen/stills/prop_scroll/prop_scroll_s542.png` | 36.1 | 2026-12-07T01:57:43-05:00 |
| prop_placards | 541 | 1024×1024 | `assets/gen/stills/prop_placards/prop_placards_s541.png` | 25.0 | 2026-12-07T01:58:08-05:00 |
| prop_placards | 542 | 1024×1024 | `assets/gen/stills/prop_placards/prop_placards_s542.png` | 23.3 | 2026-12-07T01:58:32-05:00 |
| cast_herald | 541 | 1536×1024 | `assets/gen/stills/cast_herald/cast_herald_s541.png` | 37.1 | 2026-12-07T01:59:09-05:00 |
| cast_herald | 542 | 1536×1024 | `assets/gen/stills/cast_herald/cast_herald_s542.png` | 36.0 | 2026-12-07T01:59:45-05:00 |
| cast_rumour_chorus | 541 | 1792×1024 | `assets/gen/stills/cast_rumour_chorus/cast_rumour_chorus_s541.png` | 43.2 | 2026-12-07T02:00:28-05:00 |
| cast_rumour_chorus | 542 | 1792×1024 | `assets/gen/stills/cast_rumour_chorus/cast_rumour_chorus_s542.png` | 43.1 | 2026-12-07T02:01:11-05:00 |
| cast_officials | 541 | 1792×1024 | `assets/gen/stills/cast_officials/cast_officials_s541.png` | 43.1 | 2026-12-07T02:01:54-05:00 |
| cast_officials | 542 | 1792×1024 | `assets/gen/stills/cast_officials/cast_officials_s542.png` | 42.3 | 2026-12-07T02:02:36-05:00 |
| cast_spokespeople | 541 | 1536×1024 | `assets/gen/stills/cast_spokespeople/cast_spokespeople_s541.png` | 37.0 | 2026-12-07T02:03:13-05:00 |
| cast_spokespeople | 542 | 1536×1024 | `assets/gen/stills/cast_spokespeople/cast_spokespeople_s542.png` | 36.0 | 2026-12-07T02:03:50-05:00 |
| cast_messengers | 541 | 1536×1024 | `assets/gen/stills/cast_messengers/cast_messengers_s541.png` | 37.1 | 2026-12-07T02:04:27-05:00 |
| cast_messengers | 542 | 1536×1024 | `assets/gen/stills/cast_messengers/cast_messengers_s542.png` | 36.0 | 2026-12-07T02:05:03-05:00 |
| cast_stagehands | 541 | 1536×1024 | `assets/gen/stills/cast_stagehands/cast_stagehands_s541.png` | 37.1 | 2026-12-07T02:05:40-05:00 |
| cast_stagehands | 542 | 1536×1024 | `assets/gen/stills/cast_stagehands/cast_stagehands_s542.png` | 36.1 | 2026-12-07T02:06:16-05:00 |
| cast_stage_manager | 541 | 1536×1024 | `assets/gen/stills/cast_stage_manager/cast_stage_manager_s541.png` | 37.1 | 2026-12-07T02:06:53-05:00 |
| cast_stage_manager | 542 | 1536×1024 | `assets/gen/stills/cast_stage_manager/cast_stage_manager_s542.png` | 36.0 | 2026-12-07T02:07:29-05:00 |
| plate_closed_v2 | 541 | 2560×1440 | `assets/gen/stills/plate_closed/plate_closed_v2_s541.png` | 133.8 | 2026-12-07T02:11:24-05:00 |
| plate_closed_v2 | 542 | 2560×1440 | `assets/gen/stills/plate_closed/plate_closed_v2_s542.png` | 112.1 | 2026-12-07T02:13:17-05:00 |
| plate_closed_v2 | 543 | 2560×1440 | `assets/gen/stills/plate_closed/plate_closed_v2_s543.png` | 113.8 | 2026-12-07T02:15:10-05:00 |
| plate_closed_v2 | 544 | 2560×1440 | `assets/gen/stills/plate_closed/plate_closed_v2_s544.png` | 117.1 | 2026-12-07T02:17:08-05:00 |
| cast_spokespeople_v2 | 541 | 1536×1024 | `assets/gen/stills/cast_spokespeople/cast_spokespeople_v2_s541.png` | 38.1 | 2026-12-07T02:17:46-05:00 |
| cast_spokespeople_v2 | 542 | 1536×1024 | `assets/gen/stills/cast_spokespeople/cast_spokespeople_v2_s542.png` | 36.1 | 2026-12-07T02:18:22-05:00 |
| plate_open (refs: plate_closed) | 541 | 2560×1440 | `assets/gen/stills/plate_open/plate_open_s541.png` | 161.0 | 2026-12-07T02:23:51-05:00 |
| plate_open (refs: plate_closed) | 542 | 2560×1440 | `assets/gen/stills/plate_open/plate_open_s542.png` | 141.3 | 2026-12-07T02:26:13-05:00 |
| comp_mill (refs: plate_closed, flat_mill, cast_herald, cast_rumour_chorus, cast_stagehands) | 541 | 2560×1440 | `assets/gen/stills/comp_mill/comp_mill_s541.png` | 367.3 | 2026-12-07T02:32:20-05:00 |
| comp_mill (refs: plate_closed, flat_mill, cast_herald, cast_rumour_chorus, cast_stagehands) | 542 | 2560×1440 | `assets/gen/stills/comp_mill/comp_mill_s542.png` | 358.8 | 2026-12-07T02:38:19-05:00 |
| comp_ministry (refs: plate_closed, flat_ministry, cast_herald, cast_officials, cast_stagehands) | 541 | 2560×1440 | `assets/gen/stills/comp_ministry/comp_ministry_s541.png` | 385.8 | 2026-12-07T02:45:59-05:00 |
| comp_ministry (refs: plate_closed, flat_ministry, cast_herald, cast_officials, cast_stagehands) | 542 | 2560×1440 | `assets/gen/stills/comp_ministry/comp_ministry_s542.png` | 359.2 | 2026-12-07T02:51:58-05:00 |
| comp_exchange (refs: plate_closed, flat_exchange, cast_herald, cast_stagehands, cast_messengers) | 541 | 2560×1440 | `assets/gen/stills/comp_exchange/comp_exchange_s541.png` | 361.0 | 2026-12-07T02:58:00-05:00 |
| comp_exchange (refs: plate_closed, flat_exchange, cast_herald, cast_stagehands, cast_messengers) | 542 | 2560×1440 | `assets/gen/stills/comp_exchange/comp_exchange_s542.png` | 358.9 | 2026-12-07T03:03:58-05:00 |
| comp_lab (refs: plate_closed, flat_lab, cast_herald, cast_spokespeople, cast_stagehands) | 541 | 2560×1440 | `assets/gen/stills/comp_lab/comp_lab_s541.png` | 360.7 | 2026-12-07T03:09:59-05:00 |
| comp_lab (refs: plate_closed, flat_lab, cast_herald, cast_spokespeople, cast_stagehands) | 542 | 2560×1440 | `assets/gen/stills/comp_lab/comp_lab_s542.png` | 358.8 | 2026-12-07T03:15:58-05:00 |
| comp_company (refs: plate_closed, flat_lab, cast_herald, cast_rumour_chorus, cast_officials, cast_spokespeople) | 541 | 2560×1440 | `assets/gen/stills/comp_company/comp_company_s541.png` | 428.9 | 2026-12-07T03:23:07-05:00 |
| comp_company (refs: plate_closed, flat_lab, cast_herald, cast_rumour_chorus, cast_officials, cast_spokespeople) | 542 | 2560×1440 | `assets/gen/stills/comp_company/comp_company_s542.png` | 427.5 | 2026-12-07T03:30:15-05:00 |
| comp_ministry_v2 (refs: plate_closed, flat_ministry, cast_herald, cast_officials, cast_stagehands) | 541 | 2560×1440 | `assets/gen/stills/comp_ministry/comp_ministry_v2_s541.png` | 384.6 | 2026-12-07T03:38:54-05:00 |
| comp_ministry_v2 (refs: plate_closed, flat_ministry, cast_herald, cast_officials, cast_stagehands) | 543 | 2560×1440 | `assets/gen/stills/comp_ministry/comp_ministry_v2_s543.png` | 358.9 | 2026-12-07T03:44:53-05:00 |
| comp_ministry_v2 (refs: plate_closed, flat_ministry, cast_herald, cast_officials, cast_stagehands) | 544 | 2560×1440 | `assets/gen/stills/comp_ministry/comp_ministry_v2_s544.png` | 359.8 | 2026-12-07T03:50:52-05:00 |
| comp_mill_v2 (refs: plate_closed, flat_mill, cast_herald, cast_rumour_chorus, cast_stagehands) | 541 | 2560×1440 | `assets/gen/stills/comp_mill/comp_mill_v2_s541.png` | 372.0 | 2026-12-07T03:57:05-05:00 |
| comp_mill_v2 (refs: plate_closed, flat_mill, cast_herald, cast_rumour_chorus, cast_stagehands) | 543 | 2560×1440 | `assets/gen/stills/comp_mill/comp_mill_v2_s543.png` | 359.1 | 2026-12-07T04:03:04-05:00 |
| comp_mill_v2 (refs: plate_closed, flat_mill, cast_herald, cast_rumour_chorus, cast_stagehands) | 544 | 2560×1440 | `assets/gen/stills/comp_mill/comp_mill_v2_s544.png` | 359.2 | 2026-12-07T04:09:03-05:00 |
| comp_ministry_after (inpaint of comp_ministry, region [1120, 780, 1504, 1164]) | 541 | 1024x1024 | `assets/gen/comps/comp_ministry_after/comp_ministry_after_s541_locked.png` | 67.1 | 2026-12-07T10:11:20-05:00 |
| comp_ministry_after (inpaint of comp_ministry, region [1120, 780, 1504, 1164]) | 542 | 1024x1024 | `assets/gen/comps/comp_ministry_after/comp_ministry_after_s542_locked.png` | 57.1 | 2026-12-07T10:12:18-05:00 |
| comp_ministry_after (inpaint of comp_ministry, region [1120, 780, 1504, 1164]) | 543 | 1024x1024 | `assets/gen/comps/comp_ministry_after/comp_ministry_after_s543_locked.png` | 57.2 | 2026-12-07T10:13:15-05:00 |
| comp_ministry_after (inpaint of comp_ministry, region [1120, 780, 1504, 1164]) | 544 | 1024x1024 | `assets/gen/comps/comp_ministry_after/comp_ministry_after_s544_locked.png` | 57.2 | 2026-12-07T10:14:12-05:00 |
