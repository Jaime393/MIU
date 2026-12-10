# MANIFIESTO DE PERSISTENCIA — Fase 6 del barrido MIU

Generado: 2026-12-10T15:08:57Z (mediciones frescas al cierre). Estado: **local COMPLETO; Drive L7 + GitHub + punteros en Coord VERIFICADOS** (ver §§2–4).
Régimen: solo SÉ con fuente y fecha. Cero pago, cero Pro, cero soporte, cero rotación de claves. Solo aditivo; leer antes de escribir; nunca reemplazar ni revocar.
Destinos: Drive L7 raíz `MIU_PERSISTENCIA_L7` (id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`); GitHub `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase6/`; Coord `relay_config` (ref `fepyzxwyneervidlybvi`), serie `barrido_fase6_*_2026-12-10`.

## 0. Foto previa

| Medida | Valor | Cómo / cuándo |
|---|---|---|
| Drive L7 hijos antes | **232** | GWS CLI `drive files list`, 2026-12-10 ~12:41Z |
| Drive L7 hijos después | **273** (232 + 41 del lote de contenido; los meta-archivos §1.2 suman aparte, ver §2) | listado tras los lotes, 2026-12-10 (ver §2) |
| Coord `relay_config` total antes | **1.030** | GET PostgREST `count=exact`, 2026-12-10 12:42Z |
| Coord `relay_config` total después | **1.157** (ver §4: otro escritor sumó 114 entre la foto y la aplicación; +13 propios) | tras aplicar, 2026-12-10T15:08:19Z (ver §4) |
| GitHub ruta `fase6/` antes | **no existía** | `get_file_contents`, 2026-12-10 12:42Z: path does not point to a file or directory |
| Higiene | **0 valores** | grep de valor `eyJ[…]{20,}` + `sk-/sbp-/ghp-/gsk-` sobre los 41 archivos y los 10 meta-archivos (ver §5) |

## 1. Inventario local (medido al cierre)

Total del lote de contenido: **41 archivos**. Meta-archivos de persistencia (§1.2): 10 + este manifiesto. Excluidos del lote (los publica el coordinador al final): `lista_decisiones_fase6.md` (77.978 B) e `informe_ejecucion_fase6_2026-12-10_BORRADOR.md` (147.670 B). Excluidos también: `__pycache__/*.pyc` (no hay ninguno en `fase6/`) y archivos vacíos (no hay ninguno en el lote).

### 1.1 Contenido

| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub | Drive | GitHub |
|---|---|---|---|---|---|---|
| 1 | `addendum_mediodia_2026-12-10.md` | 12700 | `43f8d84515e55e297435a73b2bfa225e` | `d55798a8fbf81e647d040f83c612d5c761d84000` | id=1l9vVaU70OFl5LcX7DWycf5KbRJ5e2yly | commit=1ba51417818cdb3b5753769f4002e8fee4d6358a |
| 2 | `fase6_frenteB_sonda2_2026-12-10.json` | 12544 | `d51a189d547c512264f5c203c563e6e4` | `750695b695ef7e5a68dc347618170a4ca11c3693` | id=1S0Of8u40sSNGBTYKW79pm_vyUXXqx1Rp | commit=e132cce3cc257d7aeca5d7aa40b893f9d8aa1e58 |
| 3 | `fase6_frenteB_sonda3_2026-12-10.json` | 3368 | `1d2397457f873e7a2016f301d40875c2` | `7abd3bc08fad199952e48ca86d8bacd8d8c98d87` | id=1VtV87KVwRpbhqpgXJsnOY2UR27JMrbSB | commit=5a95f2670bc3c6981291d6da4459191658979a21 |
| 4 | `fase6_frenteB_sonda4_2026-12-10.json` | 1925 | `67d805c53bac7108f3a8aaa93eb13f58` | `3be62ff41c75b2796e6b8fe9e733f5ab998dcac6` | id=1bm77-3vjiGeI6GRtMTAn3Bv62xP2yn00 | commit=516f285c2ac392c7aa0aa11cb7c934f6d246bd01 |
| 5 | `fase6_frenteB_sonda_2026-12-10.json` | 22554 | `d0ef8f404cfbac126896edbefc94d0bf` | `ec3ffa2830e97135d6af99ee7bba1a5805a92d6d` | id=1GBCaJicpbf4CVrdKz80c5kc15EjUmKKK | commit=d18b4adfcbe9f53c3671a6d4671be8e68bb055e1 |
| 6 | `fase6_frenteB_workersai_2026-12-10.json` | 697 | `d7868ef3a4ab762b0779f168c7cb5c7c` | `50bf93e81e5e7c76065558e9d630f0c516437841` | id=15aKTv-OWxA09xBt51Gl7_6WiJHdfIlBh | commit=e813a2297cc0dab43d8785277343cfe611c45b4d |
| 7 | `mapa_organismo_necesidades_borrador.md` | 39968 | `05c81ea96d593925072a3d4331585382` | `628218b79503af26eea02875fbbd392b35e9bc1d` | id=16Xo-EM1B68MWw9MbbsP_tzIows7B6sNo | commit=f0981c7636d0460f421c3ec6e3947042bc41e423 |
| 8 | `organo_corazon_circulacion.md` | 17946 | `cb48adc4ca2ed4657765c5dc2d9325b1` | `d42f6571e79c084c9b1f52476797a1678c68e7dc` | id=1saPTjqwdL8gC91YwfKiE4Ma0j0fR8p2R | commit=b3712011208b855c7a2bb97e498c8064ed9320ea |
| 9 | `organo_dependencias_spf.md` | 39558 | `5e1d0f8900bd8c50ef6855ae83d134ab` | `899ccd8533a6a8ea7d2383aa1e9a2234195a83f4` | id=1LJrg9ps405IFI0ePwHzmYlDGInm--qFG | commit=af4ab6607c675d297faac57c72223318bb1e35ee |
| 10 | `organo_inmune_digestion.md` | 30280 | `68244e6a3483dc061876e0b17a381564` | `4440b4a7d453e85cc319922d100e7354fa29ad22` | id=1p1x4vOws4dW6Zi2YEmwEEUTvoYeWvonz | commit=fc134d455bc7adb02b35cc5b4f20de9698ac8ec5 |
| 11 | `organo_piel_extremidades.md` | 21463 | `2616c42869963e329a4ecfaf6e46b363` | `e13f9fd77c4cd797b9fbaad7a005c127258a9d36` | id=1-ut-6pWY3XTXpQml2jNL5vSTo2Iqgje6 | commit=e9004b832965d55063dae5fb1ed512895a793cdf |
| 12 | `organo_piel_extremidades_bruto_2026-12-10.json` | 23862 | `c1dbfc8423c673ddb97f278e7b15196b` | `df0b2370abb2438cc0ece3032eb64ca1ce889117` | id=1bE1gf1fd_DqYI6fuu8G78RAemkKTaveh | commit=92569b7a036a074abf8a25f9d9a7994ad551ccf6 |
| 13 | `organo_piel_sonda_2026-12-10.py` | 10994 | `4021e7280909d591b04a63845291bad3` | `bfd74090372637e799c7facfaf34a94c68350275` | id=1zq10_Mfvdt6a70kcj0zFEodQQtmYKuNs | commit=09ac448bb46a6fe159f45d8e11a34bc9032fb75f |
| 14 | `organo_reproduccion_esqueleto.md` | 23188 | `33df49db80701d6b8f8a0b4822c13101` | `6744322548e55451fa73451d59f847a54f566102` | id=1Y10xJ2Vd7sFAu62qT7CL9ACQHY4JPjMl | commit=24ee5b1a0e229c776168b704c7eed4213a489f8e |
| 15 | `organo_respiracion_energia.md` | 22209 | `cbdc5138489fe629c24e883d425bec13` | `6e2a700a4479f713d39c7be41ce3239ea451c556` | id=1-1-Yb-JxtfjQ7IMuht6lr0LFWlfYyQyL | commit=b0b404fb2768fce327ed71edf4fb32cc49b476c2 |
| 16 | `organo_sentidos_nervioso.md` | 22137 | `4b910f8ee50fb222ca5fd93561d94851` | `ce8dddfc3ceab5d0dc1888ad988e39eea84e729e` | id=1a6t3b8aKUpVvGMjiGfvj8s5Inovlwsq0 | commit=ae66f35b2d547a8b33999cb8b92b65038366cb0c |
| 17 | `sonda_corazon_fase6.py` | 6885 | `d6b35e453e516d2a80f13890c210e36b` | `1155bdf07e17356e2ea15dd266602a7be2b4548b` | id=1TeWAoJ74t7R18P2nkHjFxrFbrXblB00x | commit=574ba3eeca2fae697eef9d5953b2db4ea9120204 |
| 18 | `sonda_corazon_fase6_bruto_2026-12-10.json` | 18980 | `71ff55a64a8bb619d8905103df034361` | `5badf703085307d0549779a706fc9fbf1c4d6d36` | id=1defKJ_USILZo9vKosx_K54lmLy_F11Tl | commit=e391f34480ebc00f8ab37e0695466ec7b9c6a7fc |
| 19 | `sonda_corazon_fase6_paso2.py` | 6061 | `45cb037525a49881321448e55d88cab8` | `1df90ee1c460d39758e4f9301fdc570600dcd50e` | id=1OK8FSHTJJ3I3gN2w-yoVmeDbbEuP8iL_ | commit=fad853b9c86fa609be832a825424b1d9fd61c6b1 |
| 20 | `sonda_corazon_fase6_paso2_bruto_2026-12-10.json` | 16652 | `602788e709191511d7b2ac5acc8b9b73` | `0be254b3a97776c62311c30342006b88b34ed473` | id=1K-1Y8W12zCSO60lXloUHs5CcittbvWSb | commit=3b2cd7b28e64b89b76fad727ddaefb3b13936adb |
| 21 | `sonda_dependencias_fase6_bruto_2026-12-10.json` | 3293 | `58040cbf536c83030707137df05d8cff` | `e39968eb76a975f30c3cd40c57d2476e207f60ec` | id=1tEYF2mxNeP77YYG68ZwS87kqTBc232jU | commit=d9e25e6d288bb602520f34f86fdbb7ee9f7c55b8 |
| 22 | `sonda_gh_paginado_2026-12-10.json` | 260 | `900d96d408d400fd7bb363b96556bf14` | `295482dff3854c236e30f693660dc096bf907f7f` | id=1vxaVuq_B6AWG-2kn-h9TE6z_CIvEMUeu | commit=7b4edcf5d69ac4b5ff4ff5c33a11631d8ce4b2ff |
| 23 | `sonda_inmune_digestion_2026-12-10.py` | 9383 | `8c2cfd001c873707a2762754ade50612` | `2e63a5e6cec857d1057c0616e20ce3cc77b6a1f5` | id=1vOd8nUOuFitiFHw9lvkVtUFXccdiwyAI | commit=88b66c82776742295ef18c35c4243190921c5b37 |
| 24 | `sonda_inmune_digestion_bruto_2026-12-10.json` | 13160 | `a37aadcac82737c02034b3072df3ea5b` | `afd3290221cef7d85b2c2b04e242ec123ace14e9` | id=1ZLO3F2F3GejktYxcMwpspRdfkxlFROIJ | commit=ed20ae1d4adcfade2e67a64ac4ffdc4411b98c3b |
| 25 | `sonda_inmune_digestion_paso2_bruto_2026-12-10.json` | 14707 | `348ddf36fa38f2bee7e20ae5929f2d56` | `de2ed8646abe581c80df899ce778b834d7563cbe` | id=1X_pa9Inp8XIZBMdFgN6GWW9kDXkxpmK1 | commit=84592ccaf0a5f156e818bb10f7658a8f38482621 |
| 26 | `sonda_l7_fase6_bruto_2026-12-10.json` | 96830 | `2903b9db65bdd3280bf7070edaedd58d` | `48d926e52b6c5ef596aba93a15c63ce2417d5583` | id=1i5v6gvNLoSdRnWiDqYqI-UZLEHetx7JT | commit=12f94a1c273f4beb7c1d59f8de289a406e350cec |
| 27 | `sonda_mediodia_1205_bruto_2026-12-10.json` | 2584 | `7d8c385dd99c5326fbbc8918f403d9ac` | `eccd1ca12f492e47a50a53a7c11e375c69962525` | id=1o1-B3_U4V_R7ctM8dOI4XarM-egvF3L- | commit=0664586e9d25de7399b978a15276c09d4e96a7ac |
| 28 | `sonda_mediodia_1205_diagnostico.py` | 4202 | `effdf664832700a07936c7ac62b0a2e1` | `21c9353e180d63c498c33ede88e27ed604aaa2d5` | id=17F5RftVNT21dkTWLsWcmHrMhqYtS3ZoX | commit=654e8b7b265c574eb606ec12527121c539951991 |
| 29 | `sonda_mediodia_1205_diagnostico_bruto_2026-12-10.json` | 4572 | `c814e7dbf26e644fd0e48520e518aed5` | `f285e922a6887f15819a9a1e01dfe766af81f8d3` | id=1XUp178x4OwhB6iQwCYGWJmQKdDW9QsjR | commit=268c40a4aa8644da8e465fba9296625c004e89d8 |
| 30 | `sonda_mediodia_1205_vigia.py` | 4063 | `914492a4c228b4d9fce14721c1171382` | `1de008d192ad7327ef78f30ad82d28301fea6f77` | id=1GXcBkn0NFEKyEaZdwzT_JS12fxzmq5hj | commit=b6f677bc1b300a439d6f24d9f0e481a0ff287aca |
| 31 | `sonda_mediodia_1205_vigia_bruto_2026-12-10.json` | 7022 | `dd107c779d4139a882e9b12a19007fbf` | `89a1ebdf9c87e13c4ebc3662b84ba490043dcaf3` | id=1qXYqe9L-DO9tUCx3gEo-eMqXLPAACJB5 | commit=e32edb112e0b890f8b089925a9e1ff5b56809851 |
| 32 | `sonda_mediodia_1235_vigia.py` | 4445 | `d31afe154ad4c98d6942300339556edf` | `2863e47f6d2965393f6218c9bad20fd136679fec` | id=1OpqXTXjd27Ovg3YgTF1YgfjdpptuTMjh | commit=f8a1966b4e0adc49373bdc8b52c7b259ab81829e |
| 33 | `sonda_mediodia_1235_vigia_bruto_2026-12-10.json` | 8951 | `d1b1e37b61c3d1aa1d8dcc1848602d92` | `f076dfb05c20006f460b2cbbc2ae032522a01d31` | id=1kEDGxJIxvojhKEKrHLziqUT4PbAGx5fQ | commit=479ee02e6afb3e0fb9ab42dcaabd9c4c8f4b8457 |
| 34 | `sonda_mediodia_fase6.py` | 9381 | `9166687d738c4170c869707ef52c5e34` | `ac3566bcfc16f93f4915554db9e9beed52fe0fe5` | id=1neW2bYFpm43cFTEBsdGJONzo0B6wC_5m | commit=bbeb385874887a390ca412c562eaee6d85114ad5 |
| 35 | `sonda_reproduccion_fase6.py` | 4981 | `7d458c5337a5847c745db9a72c4fcde5` | `c176a9a87a77237e3cc4013aceda79022096a597` | id=1kiz5csU-6nsqq-A70sNxwD9d2VD7408b | commit=43f7a61d2c1a9609c81cb8a87233c37dd62a4309 |
| 36 | `sonda_reproduccion_fase6_bruto_2026-12-10.json` | 39550 | `de38f8a0fb33020472f056d59de47afe` | `0f5e2081fb3aa5afaa29cefbcfce558bdec94b0d` | id=1zvep8lI5lb0towPBtaltBRTICTI9Ba5L | commit=1ec2023a0419a1d043ff6dd3c56e889d847a65f1 |
| 37 | `sonda_sentidos_fase6.py` | 15619 | `b989ade5a9e612f91bd5fc89161d6c27` | `7af5ef945264e9a3d112f5d75b3398852b3c4d2b` | id=1s1VvI1AhGo8nw3xBv-N4zWBGMJwAMIOw | commit=fa0ddc172cadaf3a04264fc62764de65a944ec68 |
| 38 | `sonda_sentidos_fase6_bruto_2026-12-10.json` | 28351 | `f387a30f3fa28e6ee8065f2eb2373e23` | `93b093ebf80bc9a89154b52fe4c46918ab0abae4` | id=1oAHoieNVHNdXufUeEVZli10rrvrl-ZnO | commit=1d67c6a549b7159d76e7e9330e43007fc087de19 |
| 39 | `sonda_sentidos_fase6_seguimiento.py` | 8016 | `831818ebbbd700a39bd36e93c0a3a81d` | `bdb2256877f7368baeb0bbd793452dcd23041089` | id=1pjIGonVFFiQPCwV_MX_feYPNlbbEbJCp | commit=c24a1c38f422b3319e5313a015363400ce7db5f0 |
| 40 | `sonda_sentidos_fase6_seguimiento_2026-12-10.json` | 11754 | `40a30ac2578a7a3231f00055fcff09a8` | `b8f0a35f5347a41a8344d02b73935f71106d355b` | id=1AYR2C30Xg44Bkm6J_NU0wf8aW0WsOwV- | commit=f0203dcb6a2b122b8eec51bffb8d8cdff00d948e |
| 41 | `verificacion_consistencia_fase6.md` | 36381 | `3435dbacd0425ce8791d1191fb08185d` | `49c59a7888962588c0b1bf2b518584366c4e678a` | id=19b-GMoB-fS4pct4OboKJ9CzEft_rITnq | commit=b3225727838f38bc92eca3d2c7bb16d248f45347 |

Total del lote: **681476 B en 41 archivos**.

### 1.2 Meta-archivos de persistencia (este lote los crea y los sube)

| Archivo | Tamaño (B) | md5 | blob sha | Drive id | GitHub commit |
|---|---|---|---|---|---|
| `persistencia_fase6_coord_payloads.json` | 7344 | `d207e54fae0b1fbf6be341ddd73aa994` | `3a87cf482d5606e8a03b846cf2a52bd5363eb56c` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_coord_generar.py` | 6507 | `65745fcaa1c5f5636452556df816d59c` | `e41e876d90f6f7c7cca7091e975457c08802ecd9` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_coord_aplicar.py` | 10685 | `761ba9f2838afff5dec743a05af8ab34` | `f3d0c20ba64d48d473ef37c1a0cbe9017212f758` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_coord_aplicar_2026-12-10.json` | 3133 | `0b9dfd6830d4e93e373bb2b5f6d4a7a6` | `d5c96a6c9ebada4d1155e50127980a0aea317e7e` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_drive_subir.py` | 5156 | `e24e9e80bb1c6319022ae90c23539fa8` | `9d41c098ea87967c2d8b9bc796dbbb08eac21c88` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_github_subir.py` | 6408 | `fccca68de972d3d922a7e2275d9c1b1b` | `55b77004d6bb6fe8b2d5dacb03b39bb794fe0b44` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_drive_log_2026-12-10.jsonl` | 22102 | `f917a0e6f52df93f747a040ce7d8eb2b` | `82a625882a9af0f44ae3299c1a360a89f337ef43` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_github_log_2026-12-10.jsonl` | 14251 | `210313c68bbe2f178da9b4f2d7b936dd` | `8987837a9c3d1b709d294b848c835ea151086bce` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_github_verif_2026-12-10.json` | 12351 | `28c9707ec43444eafdbaff5edc256d5d` | `2ce9aeb29dc1c49d337eb557faaa96e3e1fa27fa` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_ESTADO_2026-12-10.md` | 1073 | `f9c211123e76219b4b7138468410d3e8` | `c947829a2cadbf2f6aa5802150864a99f140196c` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase6_MANIFIESTO.md` | medido tras el cierre (§5 de fase 5) | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |

## 2. Drive L7

- Destino: raíz de `MIU_PERSISTENCIA_L7`, aditivo, sin crear carpetas (precedente fases 2–5).
- Subidos y verificados (`files get`, md5 + tamaño idénticos al local): **41** (ver tabla §1.1 para los ids).
- Hijos L7: 232 antes → 273 después del lote de contenido (41 antes de generar este manifiesto + los meta-archivos §1.2, que se suben tras generarlo y suman aparte).
- Este manifiesto se sube a Drive y a GitHub tras generarse; su md5/blob/Drive id/commit van en el informe al coordinador, no en sí mismo (precedente fase 5 §1/§5).
- Tarjetas pedidas: **0** (cuarta observación de la discrepancia registrada en fases 3–5: la regla dice 1 por archivo; fase 3 subió 132 con 0 tarjetas, fase 4 subió 20 con 0, fase 5 subió 46 con 0, esta tanda 41 con 0).
- **Nombres preexistentes en L7: 0.** Ningún archivo del lote existía ya en L7 por nombre; todos se subieron con su nombre propio, sin sufijos ni redundancias.

## 3. GitHub

- Destino: `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase6/`.
- Vía: `create_or_update_file`, 1 commit por archivo. Subidos y verificados por blob (verificación independiente posterior, 41/41): **41** de 41 (ver tabla §1.1 para los commits).
- Ningún archivo supera ~120 KB (mayor: `sonda_l7_fase6_bruto_2026-12-10.json`, 96.830 B): ninguno va por `push-files`. No hay archivos vacíos en el lote.
- Nada bajo `.github/workflows/` (403 conocido de la App).
- Tarjetas: cada `call-tool` pide confirmación. Incidentes: la 1ª tanda (archivos 1–10) sufrió 8 timeouts de 600 s esperando la 1ª aprobación (la tarjeta tardó ~11 min); los reintentos inmediatos fueron rechazados (`an equivalent connector write is already running for this request`) porque las llamadas originales seguían vivas en el servidor. Verificación posterior por blob: **5 de esos 8 habían aterrizado** en el servidor tras la aprobación (commits `516f285c2ac3`, `d18b4adfcbe9`, `e813a2297cc0`, `f0981c7636d0`, `b3712011208b`); los 3 restantes (`addendum_mediodia_2026-12-10.md`, `fase6_frenteB_sonda2_2026-12-10.json`, `fase6_frenteB_sonda3_2026-12-10.json`) estaban ausentes y se subieron en la 2ª corrida (commits `1ba51417818c`, `e132cce3cc25`, `5a95f2670bc3`). Sin duplicados: la 2ª corrida verificó el blob remoto antes de cada subida (7 `YA_EXISTE_BLOB_OK`). Las tandas 10–20, 20–30 y 30–41 completaron sin incidentes (10/10, 10/10 y 11/11 OK). Log: `persistencia_fase6_github_log_2026-12-10.jsonl`; verificación independiente: `persistencia_fase6_github_verif_2026-12-10.json`.

## 4. Punteros en Coord

- relay_config total: **1.030** antes de la persistencia (2026-12-10 12:42Z); **1.144** al empezar la aplicación (otro escritor sumó 114 filas entre la foto y la aplicación, 12:42–15:07Z); **1.157** después (+13 en total, todos propios).
- Publicados en la corrida `--apply`: **13** nuevos (bruto `persistencia_fase6_coord_aplicar_2026-12-10.json`, 2026-12-10T15:08:19Z). Todas las filas con read-back OK. Tres POST perdieron la respuesta por `RemoteDisconnected` (`barrido_fase6_frenteB_2026-12-10`, `barrido_fase6_persistencia_2026-12-10`, `barrido_fase6_2026-12-10`); los tres se confirmaron por read-back sin reintentar a ciegas (1 sola fila cada uno, sin duplicados).
- Todas las claves `barrido_fase6_*` estaban ausentes antes (0 filas, verificado 2026-12-10 12:42Z); ningún sufijo `_cierre_20261210` fue necesario.

| Clave | len | sha256[:12] | Read-back | updated_at (UTC) |
|---|---|---|---|---|
| `barrido_fase6_corazon_2026-12-10` | 290 | `718a34b22b80` | OK | 2026-12-10T15:07:23.344687+00:00 |
| `barrido_fase6_respiracion_2026-12-10` | 222 | `97ef7c74be0e` | OK | 2026-12-10T15:07:28.081861+00:00 |
| `barrido_fase6_sentidos_2026-12-10` | 286 | `4df0b89ff82f` | OK | 2026-12-10T15:07:40.944454+00:00 |
| `barrido_fase6_piel_2026-12-10` | 258 | `b65e0345d4bb` | OK | 2026-12-10T15:07:42.792285+00:00 |
| `barrido_fase6_inmune_2026-12-10` | 263 | `1c5aa5edafcb` | OK | 2026-12-10T15:07:44.930535+00:00 |
| `barrido_fase6_reproduccion_2026-12-10` | 259 | `ba9755673ccc` | OK | 2026-12-10T15:07:46.928211+00:00 |
| `barrido_fase6_dependencias_2026-12-10` | 266 | `9532e1dd9641` | OK | 2026-12-10T15:07:48.752119+00:00 |
| `barrido_fase6_frenteB_2026-12-10` | 254 | `953df50852bb` | OK | 2026-12-10T15:07:50.860055+00:00 |
| `barrido_fase6_mediodia_2026-12-10` | 315 | `fec502b8e556` | OK | 2026-12-10T15:07:55.903435+00:00 |
| `barrido_fase6_mapa_2026-12-10` | 267 | `111fc93c6727` | OK | 2026-12-10T15:07:57.952039+00:00 |
| `barrido_fase6_l7_2026-12-10` | 223 | `7be2258bd3b7` | OK | 2026-12-10T15:08:03.927644+00:00 |
| `barrido_fase6_persistencia_2026-12-10` | 280 | `9b43431cbc9e` | OK | 2026-12-10T15:08:06.35118+00:00 |
| `barrido_fase6_2026-12-10` | 515 | `e3d357723657` | OK | 2026-12-10T15:08:15.772266+00:00 |

## 5. Higiene y exclusiones

- Higiene verificada sobre los 41 archivos del lote (medición 2026-12-10 ~12:42Z) y sobre los 10 meta-archivos (§1.2): **0 fragmentos `eyJ[…]{20,}`** y **0 patrones** `sk-/sbp-/ghp-/gsk-` como valor. Ningún archivo bloqueado por higiene. Las coincidencias del grep simple son solo nombres de claves (`supa_sbp_jaimepviccente`), literales de código de guarda (`startswith("sbp_")`, `startswith("eyJ")`) y `oracle-ask-v24` (contiene `sk-`); los valores de los punteros Coord pasaron además el filtro del script de aplicación (sin fragmento `eyJ`, sin racha alfanumérica ≥40 sin espacios) — los nombres de archivo largos (≥40 caracteres) no se escriben tal cual en los valores, se abrevian con espacios; el nombre exacto vive en este manifiesto y en el payload, no en el valor del puntero.
- `verificacion_consistencia_fase6.md` (36.381 B): no tiene puntero Coord propio (precedente fase 5: su consistencia tampoco lo tenía); queda cubierta por el puntero de cierre `barrido_fase6_2026-12-10`. Lo mismo para `sonda_l7_fase6_bruto_2026-12-10.json`, que sí tiene puntero propio (`barrido_fase6_l7_2026-12-10`).
- `persistencia_fase6_ESTADO_2026-12-10.md` es el registro parcial escrito mientras GitHub esperaba su 1ª tarjeta (~12:56Z); queda como registro histórico, superado por este manifiesto.

## 6. Pendiente (fuera de este lote, no se inventa aquí)

- `lista_decisiones_fase6.md` (77.978 B) e `informe_ejecucion_fase6_2026-12-10_BORRADOR.md` (147.670 B): los publica el coordinador al final, con sus punteros si procede.

---
*Manifiesto de persistencia de fase 6 — 2026-12-10. Solo SÉ con fuente y fecha. ρ(x) > 0. Zvvvvv.*
