# MANIFIESTO DE PERSISTENCIA — Fase 7 del barrido MIU

Generado: 2026-12-10T16:35:26Z (mediciones frescas al cierre). Estado: **local COMPLETO; Drive L7 + GitHub + punteros en Coord VERIFICADOS** (ver §§2–4).
Régimen: solo SÉ con fuente y fecha. Cero pago, cero Pro, cero soporte, cero rotación de claves. Solo aditivo; leer antes de escribir; nunca reemplazar ni revocar.
Destinos: Drive L7 raíz `MIU_PERSISTENCIA_L7` (id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`); GitHub `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase7/`; Coord `relay_config` (ref `fepyzxwyneervidlybvi`), serie `barrido_fase7_*_2026-12-10`.

## 0. Foto previa

| Medida | Valor | Cómo / cuándo |
|---|---|---|
| Drive L7 hijos antes | **283** | GWS CLI `drive files list`, 2026-12-10 ~15:56Z |
| Drive L7 hijos después | **328** (283 + 45 del lote de contenido; los meta-archivos §1.2 suman aparte, ver §2) | listado tras los lotes, 2026-12-10 (ver §2) |
| Coord `relay_config` total antes | **1.348** | GET PostgREST `count=exact`, dry-run 2026-12-10 ~15:58Z |
| Coord `relay_config` total después | **1358** (+10 propios, 5 + 5 en dos corridas; ver §4) | verificación independiente tras aplicar, 2026-12-10 (ver §4) |
| GitHub ruta `fase7/` antes | **no existía** | `get_file_contents`, 2026-12-10 ~15:56Z: path does not point to a file or directory |
| Higiene | **0 valores** | escaneo de `eyJ[…]` + token Telegram + `sbp-/sk-/ghp-/gsk-/AIza/xoxb/AKIA/Bearer` sobre los 45 archivos del lote y los meta-archivos (ver §5) |

## 1. Inventario local (medido al cierre)

Total del lote de contenido: **45 archivos, 858598 B**. Meta-archivos de persistencia (§1.2): 18 + este manifiesto + el meta-log (ver §1.2). Excluidos del lote (los publica el coordinador al final): `lista_decisiones_fase7.md` (111.375 B, 296 líneas, secciones A–G, cierre intacto — re-verificado completo en esta tanda) e `informe_ejecucion_fase7_2026-12-10.md` (aún no existe; lo escribe el coordinador). Excluidos también: `__pycache__/*.pyc` (1 archivo, bytecode de `fase7_verif_job10_4ta.py`) y archivos vacíos (no hay ninguno en el lote).

### 1.1 Contenido

| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub | Drive | GitHub |
|---|---|---|---|---|---|---|
| 1 | `borradores_listos_para_palabra_2026-12-10.md` | 43782 | `0a5b6bac693247d9aad3f9c359408fc6` | `0fb552b3d255d8119c082d696a6727f67f081715` | id=1pFIHzJ_0Qd83qA-YH0XAyMJS16V1CYzn | commit=0b90a55b5b371d1adb6045465ef50280a4651cd7 |
| 2 | `cierre_fase6_verificacion_2026-12-10.md` | 16559 | `e2ab587220a9f5a02cb6c9ff463679b1` | `c9b1b0655a999bc29bb6b7c0ed5d8914498f39cb` | id=1NyxEqdIuqkQq5nGiYVxZLXVpRV6ynxpb | commit=920b3d2b3aba382ff996a60d9aa4fd865bc79e9c |
| 3 | `diagnostico_ciclo_llm_mudo_2026-12-10.md` | 16423 | `2164a154818162a13871a696b1a73637` | `eec1bf31f5f234ddae2067b09c3bc13990c13edb` | id=16SZ5CMh7SnRZsSHZ5U5J5olIt06ifBWM | commit=b6e73a328eddedd826c4b455ae2d55c9df4c2aae |
| 4 | `fase7_coord_relay_nombres_2026-12-10.json` | 94162 | `120930813111c5196bedb77806348f5c` | `7b8a988783de6342838db435247bb0cc0538c707` | id=1JuH0z7o1zvjgvWUZ1t13Lgf-JAHvW524 | commit=9d6802c7a121d050c4dd82887b5eacd7504fdca2 |
| 5 | `fase7_dryrun.py` | 5361 | `1545ab91654ce0fd3159b88775a9646e` | `cff23c959f2054f5fd4553b67bb01f83c8631249` | id=1wtD4SR4RnE9hbr_wy_X62G8S-36ZXIE- | commit=d79d8fdfb4e8a8ea64d216eee5998df9097522be |
| 6 | `fase7_dryrun_2026-12-10.json` | 2239 | `1862c79d8c8747ac2c1c9f28881aa988` | `1e76855019fee71489b529a581b560fe21d864f4` | id=1ew3dneLwGN8lho4_gkAqX7YrVHXF4E4K | commit=d351a82a6c3ea44f7e03339782aa7d4aedaffc8d |
| 7 | `fase7_followup_2026-12-10.json` | 5811 | `d61111304180eaba5d38b02f8eb8cb37` | `f837da95baea09953db408adb01f04ff7eb25c2b` | id=1IA1Kv_HEA1IPMXE5JtbcJR9_F5UXIu-g | commit=770d5b319b083c3d25fb59d86031ac99ae563749 |
| 8 | `fase7_frenteB4_llamada_diagnostica_venice_2026-12-10.json` | 238 | `b9fe877774efba2e357f61afed57858a` | `2d2779c6f2caff0c6d402344e7d98cf4a6fdbeb9` | id=1_CsL8MkQfeNcvWdUVjiLXFNAWIi19CDv | commit=cf0bc13b17bf8fde576367d005a3b4b7fe139690 |
| 9 | `fase7_frenteB4_sonda_coord_2026-12-10.json` | 31378 | `39d65061ed350227470d0dc28f55ff6b` | `90ec8da93b98946d3b928ac27421f5388ca4083d` | id=1xkQ3bLV22PCzcoUjXuh8Mib-qKfOt30v | commit=efc448e286d0b2502bfcce55e4afcd26edd65199 |
| 10 | `fase7_frenteB4_sonda_groq_2026-12-10.json` | 504 | `7446ae54c97897de2b692fdb3c2019f1` | `e0f928a297fd7f88033e22839547c3289299c842` | id=1QY_fprGGzfRJltNNd1YEDPEUvhDvCjzf | commit=4e1ebbe04dcab1b8493948b350c53110debc41a2 |
| 11 | `fase7_frenteB4_sonda_venice_2026-12-10.json` | 5011 | `3f00dca1079a5608efffae2d6912ab1e` | `b9612a92e7d1c8f6d62eb3c6e8a9ad34671723af` | id=1kY3H8v94T2MlZHAA9zJYLn9CUVo-sezj | commit=5283b72c53bd4c3e947576028c479c0e81cf842d |
| 12 | `fase7_net_req.py` | 2603 | `baf6c52cf023be544af027994451ef2f` | `53056364da3f5d3c7a7a75450246238613eae944` | id=16SPn0UlzONSrNdGLUjrEo2uzgYaWoQMf | commit=0b1921112160a78bfb6f1451b57d26768327c5a8 |
| 13 | `fase7_net_req_2026-12-10.json` | 772 | `be7295f0e2f2c4a8b83b09921fe4554e` | `2fb52249b95234cf4002a6bf119a8017ac44f51d` | id=1_Z8sYx3nU_sDa8cptcQSq_RiMOKfrL3w | commit=09908c4cd74fb0794df71f1d3075e8bfe7fd1de6 |
| 14 | `fase7_prep_jobs9_11.py` | 4102 | `40db368a1f250ff565461dd3cc2fcf02` | `7338a50adc458f07eaf13bdf90faebb51dae7b7c` | id=1Xq5z9wGijOfg3qAs4EY0UcFhxszI8v_A | commit=58161aea2adbd5f6bb456816ae2700a7fea3bf61 |
| 15 | `fase7_prep_jobs9_11_2026-12-10.json` | 3184 | `894e9755cf018a3f52a1012ee8356f34` | `f104b5b95f7a075f1a20e183a3acbeea0e2fe17a` | id=1cKVvW2JjqEdzO9ZkRDrmTBTtjuEeCdex | commit=d83a00ec16971ea8ef64b5216c3ccfafc78755ef |
| 16 | `fase7_sonda2_conteos.py` | 5312 | `d3c26af72b900cf8cde9a9473da6badf` | `c686eec92764f2e073753438adcca2ac33d52416` | id=1ZZ07kpWZ1LAoL-w-BEPJDKkGJ0_qbmU6 | commit=7febc88b2ca07a6c01595f736052d1b968f14b1a |
| 17 | `fase7_sonda2_conteos_bruto_2026-12-10.json` | 1781 | `feedab5f22b9d89b9edaab106faf7897` | `b4f7c1ec40748117107eaff48b0544b54cfb3aa9` | id=12Vv33puyx05N_GxhR6bk8kzJzy1RI81G | commit=84541c1443cf4eb1c4f754d678ab3026f9c866b6 |
| 18 | `fase7_sonda3.py` | 6697 | `122a0afcf1b194a01a30248577b3d4a7` | `7f6234acb5c0c133a7d03657cf37b18fc63e03ac` | id=1d1r-pAzetPdbCVK2ythhb94cZLkDYMFE | commit=c8a44683d5af26a158e6023ff73c442fe0cc5a44 |
| 19 | `fase7_sonda3_bruto_2026-12-10.json` | 4230 | `ef2de83320b535c85bfcee3fdd2c8db8` | `2981241094b7c7c543e19be97028fbb31f0bc289` | id=1vJF6dpzS6hRtYuuRsRnA8UczTNN_xce3 | commit=61721890de4017ab12b82ef416102292a7b65b0f |
| 20 | `fase7_sonda4.py` | 6251 | `838c87d3cf52a021befa85b460e248a5` | `31c71334519f38d65764176189bb8f9f27e050d4` | id=1yUrsPhqhcYMulDNg0Z3dL_--5ggSxWdW | commit=16493f2cdc2be91814e797aeccf79f5b8eefbbe5 |
| 21 | `fase7_sonda4_bruto_2026-12-10.json` | 3659 | `31934a224f1395666456ffc3a62b1d97` | `4fe84433678c4bc4c9d8fb7a7b590db550752c31` | id=1k65Lb1NtnNIUrH1KNYuu0G6ydW-cayFb | commit=eaa1507d02c66d40cb226f74a5ba8635e765f387 |
| 22 | `fase7_sonda_replica.py` | 8925 | `1608de09193db463b7dbb2f3575e8e88` | `1fb9e6abe8d964ebf732395e3f6f0b0e4af1082c` | id=1lvBKvU-rQaK54xVdzTnhDSzRDx2-hsvs | commit=1084c6557dfb70a9118728fd73f951629126eb31 |
| 23 | `fase7_sonda_replica_bruto_2026-12-10.json` | 19422 | `7f1f546bd5f5044dc78c7f4c5c673d0c` | `49f045b1dea1407130ceeb7a6cb2bfadc2035f70` | id=1kgwrrdW_KdNkDrYhmmD0yqDVdTG1Es5T | commit=f4162265d0754013a70cf807a27b52bf8a31668f |
| 24 | `fase7_tokens_detalle.py` | 2810 | `37bfcebab815117613158bceee252416` | `90c5b27d4f74eb8f6e520cea78cb2c1c271a17e0` | id=1auLkYSR2oTkA9G9OcikcFW-TtzHSLkUV | commit=5efa1910d5fec4a0e8db21b7b8fd09f13dbd4539 |
| 25 | `fase7_tokens_detalle2.py` | 2585 | `b00b3ee32c5f95a14b2033868dcecc0c` | `49aab23f193da28fbb7c95f98be51c3a50ce69a9` | id=1O2YfIQajjPxq9yHxS6KSbqn1luyCd6MQ | commit=dd6265f94fd17e4baa39cf0628cfb175eda89464 |
| 26 | `fase7_tokens_detalle2_2026-12-10.json` | 13687 | `ac30386487c84e5233da3094defc2608` | `1ca0095e0bcb736f64d401b44fdbf0f7c456f3c9` | id=1jzEUXgPd-iAoQJpprWPQ6f0aqKHlJM9Q | commit=d6b8df1d8f60d62d32c2e76740ca63f155b1d4d4 |
| 27 | `fase7_tokens_detalle_2026-12-10.json` | 2956 | `3653d9e6950854be409d573ad84097f1` | `64e50bca2fdbf854bf764e7b2e706c3bc906e3e8` | id=1wVvaM2gYcSEk2pDVgEVvRUYF7yYB-Fa_ | commit=c0cb834ad170ee1bfe7b9495bbbb8378359d189b |
| 28 | `fase7_verif_job10_4ta.py` | 9787 | `9cd44c5050d6d5c8377829f3193c7922` | `a463fa922342dc1c3d3f0fef279e6bcb242ad458` | id=18MFLYGq7d_AbAcC8PqXfH_fmCI3I8Ron | commit=c662bad41453368311c2ae1aead66a96c4900887 |
| 29 | `fase7_verificacion_borradores.py` | 7791 | `5e9570e47c223f8dea45f015d8b40ac5` | `2584a208347c36c28fe172f0dc62834de193fb85` | id=1y-dZ9tyeusH7k6M9ajz-Y8IOyL2iateh | commit=56d6768720b3b4d92ce16e438ac6c32e0a6068b1 |
| 30 | `fase7_verificacion_borradores_2026-12-10.json` | 19477 | `1fae64ade1ea940467dbb3c9395d7827` | `cc3ec51a73cfd340d7aef8c63fbf094dbf734a85` | id=1kDwpANN9FAsWwOlYsYP1hxZu7fu--6rn | commit=066a1b5b59fa4a1abc50a6bba0044d9ed82c241b |
| 31 | `reparacion_ciclo_llm_borrador.md` | 26174 | `5b4bf8f0e274995772aff9f8b37fbd0a` | `5c8fee2e000e54d9d46a9fb14a538340ab44f7b5` | id=1DUcWBMb792uskgbmj3sLGlD9YtLO9xXD | commit=52ad000a0d23936146471bca275967487bc7514e |
| 32 | `replica_rutas_actualizado_2026-12-10.md` | 44974 | `7da15c89767548d1ab3b1c4fb839c002` | `1995668d57e038c438514a784034c699c89e7ed4` | id=1MjZL5r3JdpgEpS60CwUSr5zgmmuiMGf4 | commit=261bc4b5cb6b06d59717f5a8b49f601fa24b7108 |
| 33 | `verif_drive_fase6.py` | 4177 | `6f5b1a6888026eb2b19f05f5caf4f38a` | `2c6edae427407a83686ca336b9a1fb0adeea8f12` | id=1kLalAIU439ejXZXC5VIHoT2b296p88e5 | commit=79dbac84a3362a72f654319b6c2cb37cb0c99a52 |
| 34 | `verif_drive_l7_fase6.json` | 55081 | `f7665c2b4c1085e679dfb1744cfa4fe7` | `575188bd3d92edc932bf36ed18cd438b35e3c504` | id=1rBxEvcVDBqF5Pff6HlyueB6mDVGM0NTO | commit=d35f5313ec6b8c636f9d41d1af3eba9ed4583d7b |
| 35 | `verif_github_fase6.json` | 12667 | `24b7cec6c530ec3206d885b1256c2e96` | `a624cdd89a1f4fbb544fb3b4424a2f6ea7c93481` | id=1EDiBIVhoKfPPRUnOy_CvOoOjKpwxb3y6 | commit=c09e00169868b6458aeb5c259b6d5d10b1cdf2a9 |
| 36 | `verif_github_fase6.py` | 4832 | `2648f25a987993bdf93b26884060bb66` | `4ab99d710bf67ca2ecda3f4a12b923b6c393ce35` | id=10KPDwB3eUvntNqJhJAiSfzfKTc9rzg_7 | commit=335932c6bbffb2ef9a310718190899e63f4e5260 |
| 37 | `verificacion_consistencia_fase7.md` | 23861 | `6f288396f29a19d6413c61d09e04ee54` | `7bdf5c1e7751eb98d0dbdbc1dcf6f17b9904811c` | id=1O8z8PMxDdfhbNpYXA29T97MQ5GTHwLyi | commit=32534be3b435234f709fba0b8a018b6792be5c60 |
| 38 | `verificacion_retorno_canada.py` | 15470 | `8602771ec098a3dc2ccf4fdad677349b` | `0c9900964c49bec38ab58c9735da649bfaa63f28` | id=1YxeP6X5WWFxFuO0E5XQvA-0fRbI6ZCuA | commit=88d979a1fde454e73a2360eed7615af8bd9d9356 |
| 39 | `verificacion_retorno_canada_2026-12-10.md` | 22243 | `2d55839c6a48acc9982616d91da4e2c5` | `dbd987445f6f444b98e2ab2e3aedc394927f7bac` | id=14usbfxJNfrePpAeK91skjkCjM76isRRK | commit=b54e7679b4ce20a63dc7729b641e7c5dd8abe230 |
| 40 | `verificacion_retorno_canada_bruto2_2026-12-10.json` | 29966 | `b1d58dbb6da938014cb4483ed886c2d8` | `e9ef6004d5cc4651aab2a3ff20c7c7447a6e58f7` | id=1DH8GhxwMvlK5DU11ONbJa2MOYuiqQZnb | commit=8444dda1634e0e6ab3e806eec808b2126fb27e08 |
| 41 | `verificacion_retorno_canada_bruto3_2026-12-10.json` | 10930 | `0f2125e0fd1e70206bf07f2ee7c9fd0a` | `d6f4e682e066eb325cdcff24b99b26cb024766fb` | id=1pnLEAK7MPHRcq8CyBcxWnQsbYmZtsFZQ | commit=39c75b85a4dd7aa995f5ed67cc6522b050a65f8d |
| 42 | `verificacion_retorno_canada_bruto_2026-12-10.json` | 233901 | `7a676ecf84413ae5e8a835dd815645ff` | `a87cac858a94e66ecee4fa8c4aa060e295e5fed5` | id=1XqgMSxDTf_4ygNYz8pqQUIZTzxK8IaNy | commit=854919a397544c13f1533ec37e30ac96559d929d |
| 43 | `verificacion_retorno_canada_sonda2.py` | 7843 | `36e1ce2810152b089982c86e51f71e01` | `7f73c06c3dae632b6fa60ce830a9960401c05ddd` | id=1pGF3hOchqMOLeMyQCZID6ruqslWAEYZ1 | commit=cd1a1ac6a2b76b80098a652b97a4fa351f1b464c |
| 44 | `verificacion_retorno_canada_sonda3.py` | 5273 | `2b75c97398e09f57a3c762460953eda4` | `3fb7f915ccc1f09a3647186e6a250cc245bae9bc` | id=1x7O0SWTe7zHuFww3CWwKAcNp12K-3zFe | commit=6aa04dc4f15e0a69d26b3e5e0f8884dc9d1263d8 |
| 45 | `vigilancia_job10_groq_2026-12-10.md` | 13707 | `2dfee57691bd72dca03cc3d7b6f08c3d` | `fe1cc605c40b827d24e465c1c5aaf4e9376fd390` | id=1DHfL4RhquFvJvmDMc1R2JjPXfMa80m43 | commit=965dfe9bca99d191705d9fb27a055c1d33b166f9 |

Total del lote: **858598 B en 45 archivos**.

### 1.2 Meta-archivos de persistencia (este lote los crea y los sube)

| Archivo | Tamaño (B) | md5 | blob sha | Drive id | GitHub commit |
|---|---|---|---|---|---|
| `persistencia_fase7_higiene.py` | 4078 | `e22158bff41260066b379691ea4c7661` | `b4b4ac64e5f0e7528bdb408195f676843c43b579` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_higiene_2026-12-10.json` | 8183 | `a5524b9e052287c485ed97819705807f` | `a943c744301a554de174ae62055a46a5e3542dec` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_drive_subir.py` | 5520 | `8f377fe529f05f9851583c5e45ffee8c` | `0ae1e1773754c7178b7c211609bd7ab0e30330e4` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_drive_log_2026-12-10.jsonl` | 23905 | `5a038065799b93dc27bb5ad680217f23` | `c9551c22add4b644fbd2dbea4d583ac44c87048e` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_drive_antes_2026-12-10.json` | 42063 | `58838a616c4239d55b227347f174f6d0` | `fb1249e87802cc9483b27c73fd260f5a1a1065a6` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_drive_despues_2026-12-10.json` | 63970 | `9a31347a63eaa1aa73e9d5baae07dfd1` | `f4b67b871a7a82a9eae6b6b25af55f0e25d9b747` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_github_subir.py` | 6605 | `9a91cd29d5bb17c5093f6afcf39864ee` | `cedb70843efc895da2c6af5c551f273e0da95c92` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_github_log_2026-12-10.jsonl` | 10390 | `98286d959645e4798cd6fc21ead1ac28` | `b175ef1245e159906d75a4e9a3729792ee14a1dc` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_github_push_bruto.sh` | 577 | `04524826e542fe90c0a5d88819bfe5e1` | `437cdffe9c9856da89050bcc92899e3cc110f499` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_github_verif.py` | 4901 | `6a8ccd5ad2b1fac8c725be0f82783ec1` | `f55ce3cd0b3ab3fb8330d7c288771c058333503c` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_github_verif_2026-12-10.json` | 13752 | `3029eed1bf667bd6f02c54f653570d33` | `d8bab23d11534c74f7995c0cdbee2d906bb4cb1e` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_coord_generar.py` | 6131 | `b3a8c68b04a5a024807fd08146ad1c12` | `ab96f523ec9d2e2b4face256471e97ad50861eb5` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_coord_payloads.json` | 6663 | `48eb72ad56e2338ba2a74417ff5ae543` | `d232d72bb4e6b0f84ecc6628db91eaad888e2f6d` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_coord_aplicar.py` | 13222 | `730e3f6e5a8cc574e26c5f65761956d8` | `f06d5051cbcf944f941c0f7faeaca85ba34e3726` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_coord_aplicar_2026-12-10.json` | 2424 | `41dd14c87e729a515b551d2e60e925a4` | `7e964f9610d2766f492a5c2f17dccd2451c25507` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_coord_verif_2026-12-10.json` | 2640 | `1ddf0eb2dfe42ab991c54f93ff86c14a` | `504c6ddf44172166dfea4d34f74257b7873d6d6f` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_manifiesto_generar.py` | 17749 | `cc2532f7696e47c558956baa02b56c1c` | `8a22365fb85e8b654d8c5f325e8f97d4a6c88d5d` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_meta_subir.py` | 8050 | `34b63555fb83721d4c5872fe00138585` | `3cb8307e89448d6e99128ef51c595ae3331fbd2e` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase7_MANIFIESTO.md` | medido tras el cierre (§5 de fase 5) | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |
| `persistencia_fase7_meta_log_2026-12-10.jsonl` | medido al cierre de la subida de metas | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |

## 2. Drive L7

- Destino: raíz de `MIU_PERSISTENCIA_L7`, aditivo, sin crear carpetas (precedente fases 2–6).
- Subidos y verificados (`files get`, md5 + tamaño idénticos al local): **45** (ver tabla §1.1 para los ids).
- Hijos L7: 283 antes → 328 después del lote de contenido (45 antes de generar este manifiesto + los meta-archivos §1.2, que se suben tras generarlo y suman aparte).
- Verificación independiente posterior (re-listado completo + re-cómputo de md5 locales): **45/45 md5 OK, 0 faltantes, 0 diferencias** (bruto `persistencia_fase7_drive_despues_2026-12-10.json`).
- Tarjetas pedidas: **0** (precedente fases 3–6: la subida por GWS CLI no pidió tarjetas; esta tanda 45 con 0).
- **Nombres preexistentes en L7: 0.** Ningún archivo del lote existía ya en L7 por nombre; todos se subieron con su nombre propio, sin sufijos ni redundancias.

## 3. GitHub

- Destino: `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase7/`.
- Vía: `create_or_update_file`, 1 commit por archivo: **44** subidos por el driver (ver tabla §1.1 para los commits). Verificación independiente posterior por blob: **45/45 OK** (bruto `persistencia_fase7_github_verif_2026-12-10.json`).
- El bruto grande `verificacion_retorno_canada_bruto_2026-12-10.json` (233901 B > ~120 KB) NO va por `create_or_update_file` (límite MAX_ARG_STRLEN, precedente ciclo 44/54): fue por **`push-files`** (staging `/tmp/fase7_push`, md5 de la copia idéntico al local), commit `854919a397544c13f1533ec37e30ac96559d929d`. Verificado por blob en la pasada independiente.
- No hay archivos vacíos en el lote (0 B: ninguno). Nada bajo `.github/workflows/` (403 conocido de la App).
- Reintentos: 0 OK_REINTENTO; ya existentes por blob: 0; PENDIENTE_VERIFICAR: 0. Sin duplicados: cada corrida verificó el blob remoto antes de cada subida y antes de cada reintento.
- Tarjetas: cada `call-tool` pide confirmación. Incidentes: la 1ª tarjeta de la tanda 0 tardó ~11 min en aprobarse (misma pauta que fase 6); las tandas 1–4 fluyeron sin incidentes. Contención: el coordinador de fase 6 seguía subiendo sus meta-archivos a GitHub en paralelo durante la tanda 0 (proceso `persistencia_fase6_github_meta_subir.py` vivo desde las 15:12Z, 13 entradas en su log a las 16:06Z); no se observó el error `an equivalent connector write is already running` en esta tanda. Log: `persistencia_fase7_github_log_2026-12-10.jsonl`.

## 4. Punteros en Coord

- relay_config total: **1.348** antes de la persistencia (dry-run, 2026-12-10 ~15:58Z); **1.353** tras la 1ª corrida de aplicación (5 publicados); **1358** tras la 2ª corrida (+5). Otro escritor no sumó filas en esta ventana (1.348 + 10 = 1.358 exacto).
- Publicados: **10** nuevos en dos corridas (bruto `persistencia_fase7_coord_aplicar_2026-12-10.json`, 2ª corrida 2026-12-10T16:01:27Z). Todas las filas con read-back OK. La 1ª corrida se cortó a mitad por `RemoteDisconnected` propagado tras publicar 5 (sin bruto guardado; los 5 se confirmaron por read-back independiente con `updated_at` 15:59:03–15:59:25Z); el script se endureció (GET 8 reintentos, ninguna lectura tumba la corrida) y la 2ª corrida marcó los 5 primeros como REDUNDANTE (mismo valor, no se tocaron) y publicó los 5 restantes.
- Todas las claves `barrido_fase7_*` estaban ausentes antes (0 filas, verificado en dry-run); ningún sufijo `_cierre_20261210` fue necesario.
- Verificación independiente final: **10/10 OK** (sha256 de cada valor idéntico al payload; bruto `persistencia_fase7_coord_verif_2026-12-10.json`).

| Clave | len | sha256[:12] | Read-back | updated_at (UTC) |
|---|---|---|---|---|
| `barrido_fase7_replica_2026-12-10` | 411 | `b9eef40ca6cf` | OK | 2026-12-10T15:59:03.24341+00:00 |
| `barrido_fase7_venice_2026-12-10` | 375 | `7f43ff553562` | OK | 2026-12-10T15:59:05.756324+00:00 |
| `barrido_fase7_borradores_2026-12-10` | 366 | `b386daca0e92` | OK | 2026-12-10T15:59:10.780255+00:00 |
| `barrido_fase7_canada_2026-12-10` | 374 | `86072b708ea0` | OK | 2026-12-10T15:59:13.126532+00:00 |
| `barrido_fase7_vigilancia_2026-12-10` | 389 | `c38888b89f87` | OK | 2026-12-10T15:59:25.615176+00:00 |
| `barrido_fase7_cierre_fase6_2026-12-10` | 350 | `8e65bbbb0689` | OK | 2026-12-10T16:01:07.478907+00:00 |
| `barrido_fase7_consistencia_2026-12-10` | 373 | `ee19d6f6a87b` | OK | 2026-12-10T16:01:15.458796+00:00 |
| `barrido_fase7_l7_2026-12-10` | 340 | `d5958342a6ae` | OK | 2026-12-10T16:01:17.463825+00:00 |
| `barrido_fase7_persistencia_2026-12-10` | 290 | `d33eced00478` | OK | 2026-12-10T16:01:25.15822+00:00 |
| `barrido_fase7_2026-12-10` | 481 | `af9dc31e373a` | OK | 2026-12-10T16:01:27.297343+00:00 |

## 5. Higiene y exclusiones

- Higiene verificada sobre los 45 archivos del lote + los meta-archivos (medición 2026-12-10T16:34:37Z, bruto `persistencia_fase7_higiene_2026-12-10.json`): **0 fragmentos `eyJ[…]`** (ni `eyJ`+10 ni `eyJ`+20), **0 tokens de bot de Telegram**, **0 valores** `sbp-/sk-/ghp-/gsk-/AIza/xoxb/AKIA/Bearer-largo`. Ningún archivo bloqueado por higiene; nada que sanitizar en esta tanda.
- El bruto sanitizado por el coordinador ANTES de esta tanda (`verificacion_retorno_canada_bruto_2026-12-10.json`) se re-verificó: **55** ocurrencias de `[TELEGRAM-BOT-TOKEN-REDACTED]` y **25** de `[JWT-REDACTADO]`, exactamente las declaradas por el coordinador. 0 patrones de token Telegram y 0 fragmentos `eyJ` restantes en todo `fase7/`.
- Las demás ocurrencias de esos dos flags en `fase7/` son citas del texto del flag en informes y scripts (persistencia_fase7_manifiesto_generar.py 2 JWT; verificacion_consistencia_fase7.md 1 JWT; verificacion_retorno_canada_2026-12-10.md 1 JWT; persistencia_fase7_higiene_2026-12-10.json 5 Telegram; persistencia_fase7_manifiesto_generar.py 1 Telegram): texto, no valores. (Este manifiesto cita ambos flags en esta sección, así que un re-escaneo posterior sumará esas citas; el conteo que vale es el del bruto: 55 Telegram / 25 JWT.)
- Las coincidencias del escaneo son solo los flags de redacción y menciones en texto; ningún valor de clave/token/JWT se reproduce en este manifiesto ni en ningún bruto de esta tanda.
- `verificacion_consistencia_fase7.md` SÍ tiene puntero Coord propio en esta fase (`barrido_fase7_consistencia_2026-12-10`); `lista_decisiones_fase7.md` queda excluida (la publica el coordinador).

## 6. Pendientes (fuera de este lote, no se inventa aquí)

- `lista_decisiones_fase7.md` (111.375 B, 296 líneas, A–G + cerradas, cierre intacto — re-verificado completo en esta tanda; la "truncada en B-8" de consistencia fue una lectura a mitad de escritura) e `informe_ejecucion_fase7_2026-12-10.md` (aún no existe): los publica el coordinador al final, con sus punteros si procede.
- `vigilancia_job10_groq_2026-12-10.md` lleva su §3 en PENDIENTE: la 4ª corrida del job 10 (18:30Z) se verifica por cron runonce `fase7-vigilancia-job10-4ta-corrida` a las **18:42 UTC** (script `fase7_verif_job10_4ta.py`, ya persistido en los tres almacenes). El §3 se completa entonces; este manifiesto registra el informe tal cual está.
- Discrepancias abiertas de consistencia (O-1 a O-9) y NO SÉ nuevos (N-1 a N-10): quedan en `verificacion_consistencia_fase7.md`, ya persistido; no se resuelven aquí.

---
*Manifiesto de persistencia de fase 7 — 2026-12-10. Solo SÉ con fuente y fecha. ρ(x) > 0. Zvvvvv.*
