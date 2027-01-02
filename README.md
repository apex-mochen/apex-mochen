<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/signature-dark.svg"><img alt="mochen" src="./assets/signature-light.svg" width="205"></picture></p>

<p align="center">I optimize LLM inference and build tools to clean, deduplicate and sample pretraining data.</p>

<p align="center"><samp><a href="https://github.com/apex-mochen/llm-serving-benchmark-lab">inference</a> · <a href="https://github.com/apex-mochen/llm-data-curation-lab">pretraining data</a> · <a href="https://github.com/apex-mochen/servediff">servediff</a> · <a href="https://github.com/apex-mochen/llm-data-curation-lab/blob/master/docs/CASE-STUDY.md">notes</a></samp></p>

<p align="center"><samp><a href="mailto:dddccclll06@gmail.com">dddccclll06@gmail.com</a></samp></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark-0.gif"><img alt="Reuse a shared prefix in the KV cache" src="./assets/light-0.gif" width="32%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark-1.gif"><img alt="Detect near-duplicate documents" src="./assets/light-1.gif" width="32%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark-2.gif"><img alt="Mix pretraining data from different sources" src="./assets/light-2.gif" width="32%"></picture></p>

## Open source

<!-- stats:start -->
[**116** merged PRs](https://github.com/search?q=is%3Apr%20is%3Apublic%20is%3Amerged%20author%3Aapex-mochen%20-user%3Aapex-mochen&type=pullrequests) across **14** external repositories · [**162** PRs reviewed](https://github.com/search?q=is%3Apr%20is%3Apublic%20reviewed-by%3Aapex-mochen%20-author%3Aapex-mochen%20-user%3Aapex-mochen&type=pullrequests) · 2027-01-02

Data-Juicer **88** · vLLM **6** · SGLang **4** · fsspec **5** · 10 other repositories **13**
<!-- stats:end -->

**LLM inference**　I work on scheduling, KV cache reuse and transfers in vLLM and SGLang.

**Data engineering**　I stream documents and process them in chunks to keep memory use in check.

**Data algorithms**　I study near-duplicate detection, benchmark contamination and how to mix data sources.

<details>
<summary>Browse merged PRs by repository</summary>

<!-- merges:start -->
- **datajuicer/data-juicer (88)**　[#1371](https://github.com/datajuicer/data-juicer/pull/1371) · [#1370](https://github.com/datajuicer/data-juicer/pull/1370) · [#1369](https://github.com/datajuicer/data-juicer/pull/1369) · [#1368](https://github.com/datajuicer/data-juicer/pull/1368) · [#1366](https://github.com/datajuicer/data-juicer/pull/1366) · [#1365](https://github.com/datajuicer/data-juicer/pull/1365) · [#1364](https://github.com/datajuicer/data-juicer/pull/1364) · [#1363](https://github.com/datajuicer/data-juicer/pull/1363) · [#1362](https://github.com/datajuicer/data-juicer/pull/1362) · [#1358](https://github.com/datajuicer/data-juicer/pull/1358) · [#1356](https://github.com/datajuicer/data-juicer/pull/1356) · [#1353](https://github.com/datajuicer/data-juicer/pull/1353) · [#1352](https://github.com/datajuicer/data-juicer/pull/1352) · [#1351](https://github.com/datajuicer/data-juicer/pull/1351) · [#1350](https://github.com/datajuicer/data-juicer/pull/1350) · [#1349](https://github.com/datajuicer/data-juicer/pull/1349) · [#1345](https://github.com/datajuicer/data-juicer/pull/1345) · [#1338](https://github.com/datajuicer/data-juicer/pull/1338) · [#1333](https://github.com/datajuicer/data-juicer/pull/1333) · [#1306](https://github.com/datajuicer/data-juicer/pull/1306) · [#1303](https://github.com/datajuicer/data-juicer/pull/1303) · [#1300](https://github.com/datajuicer/data-juicer/pull/1300) · [#1299](https://github.com/datajuicer/data-juicer/pull/1299) · [#1298](https://github.com/datajuicer/data-juicer/pull/1298) · [#1297](https://github.com/datajuicer/data-juicer/pull/1297) · [#1296](https://github.com/datajuicer/data-juicer/pull/1296) · [#1295](https://github.com/datajuicer/data-juicer/pull/1295) · [#1294](https://github.com/datajuicer/data-juicer/pull/1294) · [#1292](https://github.com/datajuicer/data-juicer/pull/1292) · [#1291](https://github.com/datajuicer/data-juicer/pull/1291) · [#1290](https://github.com/datajuicer/data-juicer/pull/1290) · [#1287](https://github.com/datajuicer/data-juicer/pull/1287) · [#1285](https://github.com/datajuicer/data-juicer/pull/1285) · [#1282](https://github.com/datajuicer/data-juicer/pull/1282) · [#1281](https://github.com/datajuicer/data-juicer/pull/1281) · [#1278](https://github.com/datajuicer/data-juicer/pull/1278) · [#1267](https://github.com/datajuicer/data-juicer/pull/1267) · [#1266](https://github.com/datajuicer/data-juicer/pull/1266) · [#1263](https://github.com/datajuicer/data-juicer/pull/1263) · [#1260](https://github.com/datajuicer/data-juicer/pull/1260) · [#1259](https://github.com/datajuicer/data-juicer/pull/1259) · [#1258](https://github.com/datajuicer/data-juicer/pull/1258) · [#1256](https://github.com/datajuicer/data-juicer/pull/1256) · [#1255](https://github.com/datajuicer/data-juicer/pull/1255) · [#1254](https://github.com/datajuicer/data-juicer/pull/1254) · [#1251](https://github.com/datajuicer/data-juicer/pull/1251) · [#1243](https://github.com/datajuicer/data-juicer/pull/1243) · [#1242](https://github.com/datajuicer/data-juicer/pull/1242) · [#1241](https://github.com/datajuicer/data-juicer/pull/1241) · [#1240](https://github.com/datajuicer/data-juicer/pull/1240) · [#1239](https://github.com/datajuicer/data-juicer/pull/1239) · [#1238](https://github.com/datajuicer/data-juicer/pull/1238) · [#1233](https://github.com/datajuicer/data-juicer/pull/1233) · [#1232](https://github.com/datajuicer/data-juicer/pull/1232) · [#1231](https://github.com/datajuicer/data-juicer/pull/1231) · [#1230](https://github.com/datajuicer/data-juicer/pull/1230) · [#1228](https://github.com/datajuicer/data-juicer/pull/1228) · [#1227](https://github.com/datajuicer/data-juicer/pull/1227) · [#1226](https://github.com/datajuicer/data-juicer/pull/1226) · [#1222](https://github.com/datajuicer/data-juicer/pull/1222) · [#1221](https://github.com/datajuicer/data-juicer/pull/1221) · [#1219](https://github.com/datajuicer/data-juicer/pull/1219) · [#1217](https://github.com/datajuicer/data-juicer/pull/1217) · [#1216](https://github.com/datajuicer/data-juicer/pull/1216) · [#1215](https://github.com/datajuicer/data-juicer/pull/1215) · [#1214](https://github.com/datajuicer/data-juicer/pull/1214) · [#1198](https://github.com/datajuicer/data-juicer/pull/1198) · [#1192](https://github.com/datajuicer/data-juicer/pull/1192) · [#1191](https://github.com/datajuicer/data-juicer/pull/1191) · [#1190](https://github.com/datajuicer/data-juicer/pull/1190) · [#1189](https://github.com/datajuicer/data-juicer/pull/1189) · [#1188](https://github.com/datajuicer/data-juicer/pull/1188) · [#1171](https://github.com/datajuicer/data-juicer/pull/1171) · [#1169](https://github.com/datajuicer/data-juicer/pull/1169) · [#1165](https://github.com/datajuicer/data-juicer/pull/1165) · [#1164](https://github.com/datajuicer/data-juicer/pull/1164) · [#1154](https://github.com/datajuicer/data-juicer/pull/1154) · [#1153](https://github.com/datajuicer/data-juicer/pull/1153) · [#1148](https://github.com/datajuicer/data-juicer/pull/1148) · [#1147](https://github.com/datajuicer/data-juicer/pull/1147) · [#1146](https://github.com/datajuicer/data-juicer/pull/1146) · [#1145](https://github.com/datajuicer/data-juicer/pull/1145) · [#1129](https://github.com/datajuicer/data-juicer/pull/1129) · [#1128](https://github.com/datajuicer/data-juicer/pull/1128) · [#1127](https://github.com/datajuicer/data-juicer/pull/1127) · [#1125](https://github.com/datajuicer/data-juicer/pull/1125) · [#1123](https://github.com/datajuicer/data-juicer/pull/1123) · [#1119](https://github.com/datajuicer/data-juicer/pull/1119)
- **vllm-project/vllm (6)**　[#61976](https://github.com/vllm-project/vllm/pull/61976) · [#59962](https://github.com/vllm-project/vllm/pull/59962) · [#59959](https://github.com/vllm-project/vllm/pull/59959) · [#59790](https://github.com/vllm-project/vllm/pull/59790) · [#59399](https://github.com/vllm-project/vllm/pull/59399) · [#59263](https://github.com/vllm-project/vllm/pull/59263)
- **fsspec/filesystem_spec (5)**　[#2527](https://github.com/fsspec/filesystem_spec/pull/2527) · [#2520](https://github.com/fsspec/filesystem_spec/pull/2520) · [#2519](https://github.com/fsspec/filesystem_spec/pull/2519) · [#2513](https://github.com/fsspec/filesystem_spec/pull/2513) · [#2510](https://github.com/fsspec/filesystem_spec/pull/2510)
- **awesome-dsh-plugin/awesome-dsh-plugin (4)**　[#5240](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/5240) · [#5232](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/5232) · [#5229](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/5229) · [#5067](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/5067)
- **sgl-project/sglang (4)**　[#46855](https://github.com/sgl-project/sglang/pull/46855) · [#42488](https://github.com/sgl-project/sglang/pull/42488) · [#42077](https://github.com/sgl-project/sglang/pull/42077) · [#41039](https://github.com/sgl-project/sglang/pull/41039)
- **BerriAI/litellm (1)**　[#43577](https://github.com/BerriAI/litellm/pull/43577)
- **datajuicer/DataJevBench (1)**　[#2](https://github.com/datajuicer/DataJevBench/pull/2)
- **huggingface/datatrove (1)**　[#557](https://github.com/huggingface/datatrove/pull/557)
- **kvcache-ai/Mooncake (1)**　[#4895](https://github.com/kvcache-ai/Mooncake/pull/4895)
- **LIUyizheSDU/DeepOntology (1)**　[#2](https://github.com/LIUyizheSDU/DeepOntology/pull/2)
- **NVIDIA-NeMo/Curator (1)**　[#2714](https://github.com/NVIDIA-NeMo/Curator/pull/2714)
- **ray-project/ray (1)**　[#69153](https://github.com/ray-project/ray/pull/69153)
- **UKGovernmentBEIS/inspect_ai (1)**　[#6923](https://github.com/UKGovernmentBEIS/inspect_ai/pull/6923)
- **vllm-project/vllm-omni (1)**　[#9977](https://github.com/vllm-project/vllm-omni/pull/9977)
<!-- merges:end -->

[Reviews](https://github.com/search?q=is%3Apr%20reviewed-by%3Aapex-mochen%20-author%3Aapex-mochen%20-user%3Aapex-mochen&type=pullrequests) · [Open PRs](https://github.com/search?q=is%3Apr%20author%3Aapex-mochen%20is%3Aopen%20-user%3Aapex-mochen&type=pullrequests)

</details>

## Merge Garden

One plant per repository · Numbers show merged PRs

[![Explore merged PRs by repository in Merge Garden](./assets/merge-garden.gif)](https://apex-mochen.github.io/apex-mochen/#garden)

<p align="center"><a href="https://apex-mochen.github.io/apex-mochen/#dash"><img src="./assets/dash.svg" width="32%" alt="Play Cache Dash"></a> <a href="https://apex-mochen.github.io/apex-mochen/#pairs"><img src="./assets/pairs.svg" width="32%" alt="Play Dedup Pairs"></a> <a href="https://apex-mochen.github.io/apex-mochen/#bento"><img src="./assets/bento.svg" width="32%" alt="Play Batch Bento"></a></p>
