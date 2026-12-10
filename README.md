# Novel Humanizer (`v2.0` Pure-Literary Suite)

<p align="left">
  <a href="https://huggingface.co/HiggsQi/novel-humanizer"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Download%20Weights%20%26%20GGUF-FFD21E?style=for-the-badge&logo=huggingface&logoColor=000" alt="Hugging Face Weights"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-blue?style=for-the-badge" alt="License: Apache-2.0"></a>
  <a href="https://github.com/HiggsQi/essay-humanizer"><img src="https://img.shields.io/badge/Sister%20Project-essay--humanizer-6f42c1?style=for-the-badge" alt="Sister Project"></a>
</p>

> [!IMPORTANT]
> ### 🤗 模型权重与 GGUF 下载 / Model Weights on Hugging Face
>
> **👉 [https://huggingface.co/HiggsQi/novel-humanizer](https://huggingface.co/HiggsQi/novel-humanizer)**
>
> 所有 `.gguf` 离线量化版（`9B v2.0 Q4_K_M`）与 `.safetensors` LoRA 权重（`9B v2.0` / `35B-A3B v2.0` / `9B v1.0-Clean`）均托管在 Hugging Face；本 GitHub 仓库存放完整说明文档、Ollama `Modelfile`、评测数据、适配器配置与一键下载/推理脚本。
>
> ```bash
> python scripts/download_weights.py --tier 9b-gguf   # or 9b-lora / 35b-lora
> ```


**Novel Humanizer** is a multi-tier Chinese fiction polishing model suite (`9B` local flagship & `35B-A3B` cloud flagship). It is the creative-writing sister project to **[HiggsQi/essay-humanizer](https://huggingface.co/HiggsQi/essay-humanizer)** (which focuses on Chinese argumentative essays and GB/T 6447 STEM journal abstracts).

Unlike detector-chasing rewriters, **Novel Humanizer `v2.0`** is aligned purely toward **authentic human literary craft**: eliminating mechanical AI micro-expression clichés (*“瞳孔骤缩”“空气仿佛凝固”“嘴角勾起一抹弧度”“命运的齿轮”*), translationese, wooden dialogue tags, and preachy endings, while strictly preserving **100% of plot events, character names, worldbuilding settings, POV consistency, and chapter pacing**.

---

## Release Highlights & Model Family (`v2.0`)

| Model | Path in Repo | Base Model | Highlights & Recommended Use |
| :--- | :--- | :--- | :--- |
| ⭐ **`9B v2.0` (GGUF + LoRA)** | `v2.0/novel-humanizer-9b-v2.0-gguf/`<br>`v2.0/novel-humanizer-9b-v2.0-lora/` | `Qwen3.5-9B-Base` | **Local flagship (`5.83 GB Q4_K_M`, 8–12 GB VRAM).** RFT SFT → ORPO → 40-step GRPO; **100% clean EOS**, #1 raw literary (**`77.57`**) & genre voice (**`d4=4.37`**), `-60%` clichés. |
| ⭐ **`35B-A3B v2.0` (LoRA)** | `v2.0/novel-humanizer-35b-a3b-v2.0-lora/` | `Qwen4-35B-A3B` | **Cloud / high-VRAM flagship.** EOS-safe SFT → Gold → ORPO; cures `v1` runaway loops (**`96.2%` EOS**, `len_ratio=0.879`), `+18.62` capped gain, peak **`91.4–95.2`**. |
| **`9B v1.0-Clean` (LoRA)** | `v1.0-clean/novel-humanizer-9b-clean-lora/` | `Qwen3.5-9B-Base` | **Conservative baseline.** Clean SFT + ORPO; highest conservative `mean_capped` (**`71.67`**, `17/26` zero-gate) with minimal structural edits. |

---

## Benchmarks & Evaluation

### Unified 26-Chapter Unseen Cross-Genre Blind Benchmark

All models are evaluated verbatim on the same **26-chapter held-out cross-genre suite** (urban fantasy, suspense/realism, epic sci-fi, hard sci-fi, ensemble fantasy, classical wuxia), scored blindly by an **internal literary rubric judge** (6 weighted craft dimensions + 7 hard gates: mechanical `N1/N2/N3/N5` + semantic `N4/N6/N7`). Full aggregate metrics: [`eval/novel_v20_summary_metrics.json`](eval/novel_v20_summary_metrics.json).

| Model | `raw` | `capped` | `d4` | `d5` | Zero-Gate | Better | EOS | `len` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `9B v1.0` | 75.65 | 64.21 | 4.24 | 4.65 | 10/26 | 13/26 | — | 0.94 |
| `9B v1.0-Clean` | 77.15 | **71.67** | 4.33 | **4.78** | **17/26** | **18/26** | — | 0.93 |
| `9B v2.0 ORPO` | 76.48 | 67.10 | 4.31 | 4.69 | 14/26 | **18/26** | 96.2% | 0.96 |
| ⭐ **`9B v2.0 GRPO`** | **77.57** | 68.41 | **4.37** | 4.68 | 15/26 | 17/26 | **100%** | 0.94 |
| ⭐ **`35B-A3B v2.0`** | 77.07 | 68.07 | 4.28 | 4.62 | 12/26 | 17/26 | **96.2%** | 0.88 |

> **Key Takeaways:**
> - **`9B v2.0 GRPO`** outperforms `9B v2.0 ORPO` across every core metric (`mean_raw 76.48→77.57`, `mean_capped 67.10→68.41`, `zero_gate 14→15/26`, `EOS 96.2%→100.0%`, clichés `8→6`) and ranks **#1 overall in raw literary craft and genre-register adaptation**.
> - **`35B-A3B v2.0`** eliminates the `v1` EOS-loop collapse (`mean_capped 49.45 → 68.07`, `len_ratio 1.49× → 0.879`) and reaches **`91.4–95.2`** on zero-gate chapters across wuxia, realism, and epic sci-fi. Its main remaining cap trigger is occasional literary long sentences exceeding 150 characters (`N3`).
> - **`9B v1.0-Clean`** remains included as a conservative option for workflows prioritizing strict punctuation/length stability (`mean_capped 71.67`).

> **Third-Party AI-Detector Expectations (Honest Disclosure / 第三方 AI 率检测实测说明):**
> - Because **Novel Humanizer `v2.0`** optimizes purely for **human literary quality** rather than overfitting to any specific commercial AI detector, **passing third-party AI detectors at 100% is NOT guaranteed**.
> - In real-world third-party Chinese AIGC detector spot checks, outputs typically exhibit **~5% suspected AI-assisted rate on average**, with **occasional ~2% confirmed/high-confidence AI flags observed in a very small number of edge samples**.
> - *说明：本套件以纯文学可读性与真人笔感为核心目标，**不保证任何第三方 AI 率检测 100% 通过**；实测平均约有 **5% 左右疑似 AI**，并在极少数样例中偶发出现 **2% 左右实锤 AI**。如对特定平台检测极度敏感，建议结合二次人工润色或轻微调高采样随机性复核。*

---

## Side-by-Side Original Rewrite Examples (Zero-Copyright Verbatim Runs)

Both passages below are **100% original, zero-copyright Chinese fiction drafts (~1,350 characters each)** intentionally written with typical LLM AI-slop habits (*“嘴角勾起一抹弧度”“空气仿佛凝固”“一股难以言喻的寒意”“眼中闪过一丝”“深吸了一口气”“命运的齿轮”*), then run **verbatim** (single-shot, `seed=42`, `temp=0.68`, `top_p=0.92`, `repetition_penalty=1.06`, zero cherry-picking or manual post-editing) through **`Novel Humanizer 9B v2.0 GRPO`** and **`Novel Humanizer 35B-A3B v2.0`**, and scored blindly on our internal literary rubric (Mode S).

| Original Scene | Version | Length | AI Cliché Hits | Blind Literary Score (`raw` / `capped`) | Hard Gates |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Example 1: Urban Suspense**<br>*(Rainy-Night Used Bookstore)* | Original AI Draft | 1,398 chars | 18 hits | 54.8 / 54.8 (`d5 = 1.5`) | `N7_ai_preachy_ending` |
| | `9B v2.0 GRPO` (Local) | 1,337 chars (`0.96×`) | **3 hits (`-83%`)** | 56.8 / 55.0 (`d5 = 2.0`) | `N7_ai_preachy_ending` |
| | ⭐ **`35B-A3B v2.0`** (Cloud) | 821 chars (`0.59×`) | **2 hits (`-89%`)** | **78.0 / 78.0 (`+23.2`, `d5 = 4.0`)** | **None (`[]`)** |
| **Example 2: Hard Sci-Fi**<br>*(Jovian Relay "灰隼七号")* | Original AI Draft | 1,336 chars | 15 hits | 58.2 / 55.0 (`d5 = 2.0`) | `N7_ai_preachy_ending` |
| | `9B v2.0 GRPO` (Local) | 947 chars (`0.71×`) | **4 hits (`-73%`)** | 59.0 / 55.0 (`d5 = 2.0`) | `N7_ai_preachy_ending` |
| | ⭐ **`35B-A3B v2.0`** (Cloud) | 766 chars (`0.57×`) | **1 hit (`-93%`)** | **83.2 / 83.2 (`+28.2`, `d5 = 4.5`)** | **None (`[]`)** |

> **What this side-by-side shows honestly:**
> - **`35B-A3B v2.0`** aggressively strips bloated psychological narration & micro-expression filler (`-89%` to `-93%` clichés), completely amputates the cheesy *“这一刻……终于明白了 / 命运的齿轮”* (`N7`) preachy endings, and delivers crisp, high-tension endings (`54.8 → 78.0` and `55.0 → 83.2`).
> - **`9B v2.0 GRPO`** stays closer to original chapter length (`0.71–0.96×`) and clears `73–83%` of mechanical clichés locally on 8–12 GB VRAM, though on single-shot `seed=42` it can occasionally keep a residual closing cliché if the input explicitly ends with one (re-sampling once resolves this cleanly).

<details>
<summary><b>Example 1 | Urban Suspense — Rainy-Night Used Bookstore (Click to expand verbatim Before / After)</b></summary>

#### Original AI Draft (`1,398` chars · `18` cliché hits · Blind Score: `54.8`)
> 暴雨如注，狠狠砸在城中村低矮破旧的铁皮棚上，发出连绵不绝的沉闷声响。巷口霓虹的残光顺着布满水汽的玻璃门淌进快打烊的旧书店，在逼仄店堂里投下摇曳不定的红影。挂钟已过十一点半，空气中弥漫着陈年霉纸与潮土交织的气息，透着一种令人心神不宁的压抑。
>
> 柜台后，店主沈淮伏在昏黄的台灯下，整理着下午从拆迁老宅收来的旧相册。手指抚过封底时，他不由得停顿了一下——发胀的夹层里似乎藏着什么秘密。沈淮拿起裁纸刀小心撬开纸缝，指尖很快触到一片冰凉硬物。他将其抽出，凑到灯泡下一照，呼吸顿时一滞，一股难以言喻的寒意顺着脊背缓缓爬了上来。那截暗褐色底片里，赫然映出十年前轰动全城的东郊水库失踪案现场，画面近景的锈铁栅上，竟多出一只僵硬的手，而那只手的无名指缺了半截。他深吸了一口气，强压下心头翻涌的惊骇，暗自思忖：警方当年从未公布过这只手，这张底片怎么会藏在普通相册里？
>
> “叮铃——”门上的铜铃猛地脆响，冷湿的雨腥气瞬间灌满屋内。
>
> 沈淮心头一凛，手腕一翻，将底片不动声色地压进账本底下。穿黑色雨衣的陌生访客推门而入，衣摆滴下的雨水在水泥地上洇出深斑。来人掀开帽檐，露出一张瘦削苍白的脸。林川的目光看似随意地扫过满架旧书，眼中却闪过一丝不易察觉的锐光，精准定在沈淮尚未收回的右手上。
>
> “打扰老板清静了。”林川嘴角勾起一抹温和的弧度，缓缓开口，“听说近来这儿收了本绝版《南城旧志》，不知肯开什么价？”他缓步走近，左手轻轻按在柜台玻璃上，指节微微泛白。
>
> 沈淮心中警铃大作，一股莫名的危机感涌上心头，面上却依旧强装镇定。他清楚暴雨深夜绝不会有寻常藏书客专程造访，便合拢账本，掌心稳稳压住书脊，沉声道：“那书受了潮，书页早已发脆，卖不出好价。先生冒这么大的雨过来，寻的恐怕不只是县志吧。”
>
> 林川眼尾微弯，嘴角再次勾起一抹意味深长的弧度，视线滑向账本旁半露的相册一角：“老板果然是明白人。旧书旧影本就同源，听说老宅流出来的那批旧货里，还夹着几本十年前的相册与旧底子。有些东西在暗处埋得太久，一旦见了光，对彼此都未必体面。你开个价，我替你一并收了，也省得惹上不必要的麻烦。”
>
> 空气仿佛在这一刻彻底凝固了，剑拔弩张的气氛在逼仄的店堂里悄然蔓延。沈淮不禁感到后背渗出一层冷汗，心里非常清楚对方已经撕下伪装、步步紧逼，目的正是账本底下那张足以揭开十年前真相的底片。此刻若是露出半分怯意，恐怕立刻便会陷入被动。他深吸了一口气，强压下心底翻涌的紧张，迎着林川幽深难测的目光沉声道：“小店虽然偏僻，做生意却向来讲究规矩。进了柜台的旧账，总得先看清底细才好定价。先生如此急着连书带影一起买断，莫非是怕里头藏着什么见不得人的东西？”
>
> 听完这番话，笑意在林川唇边瞬间荡然无存，他眼中闪过一丝不易察觉的森冷杀意，整个人周身仿佛骤然笼罩上一层寒霜。他藏在黑色雨衣里的右手微微一沉，似乎悄然握住了什么坚硬之物，按在玻璃上的左手也随之猛然收紧。台灯斜光悄然落下，沈淮无意间垂眸一瞥，瞳孔不由得骤然收缩，只觉得浑身血液瞬间凉了半截——林川左手的无名指竟赫然缺了半截，与底片近景里死死攥着铁栅的那只手分毫不差！就在沈淮心神剧震之际，玻璃门外漆黑的雨幕中倏然亮起两道刺目惨白的车灯，低沉的引擎轰鸣隔窗传来，将整间旧书店死死钉在了雨夜里。
>
> 这一刻，沈淮终于明白了，十年前那场从未落幕的噩梦已经找上了门，而命运的齿轮，也在这个暴雨深夜再次冷酷地开始转动。

#### `Novel Humanizer 35B-A3B v2.0` Verbatim Rewrite (`821` chars · `2` cliché hits · Blind Score: `78.0`, `hard_gates: []`)
> 暴雨砸在城中村的铁皮棚上，响成一片，巷口的霓虹透过玻璃门照进快打烊的旧书店，店里只有沈淮一人，挂着钟已过十一点半，店里都是旧书和潮湿的霉纸味。
> 沈淮正在整理下午从拆迁老宅收来的旧相册，手指摸到发胀的夹层，拿起裁纸刀小心撬开，里面掉出来一张暗褐色的底片。
> 沈淮拿起来对着灯泡看了一眼，呼吸一滞，底片上赫然是十年前轰动全城的东郊水库失踪案的现场，近景里的锈铁栅上还有一只手，那只手的无名指缺了一截。
> 沈淮深吸一口气，暗自嘀咕：警方当年并没有公布过这只手，这张底片为什么会放在普通的相册里？
> “叮铃——”门上的铜铃响了。
> 沈淮心下一沉，把底片压在账本下面。穿雨衣的陌生人走进来，掀开帽子，露出一张瘦削的脸，目光在满屋子的旧书里扫了一圈，停在沈淮还没收回的手上。
> “打扰老板了。”林川说，“听说最近这儿收了本《南城旧志》，不知道老板肯开什么价。”
> 林川走到柜台前，把手按在玻璃上。
> 沈淮知道这种时候不会有什么人冒雨来买书，他合上账本，把手按在账本上面，说：“那本书受了潮，里面的纸都发脆了，卖不出价钱。先生这么大雨过来，找的不只是县志吧。”
> 林川笑了笑，目光落在账本旁的相册上：“老板是明白人，旧书旧影本来就是一回事，听说老宅流出来的那批旧货里还有几本相册和底子，那些东西在暗处埋了太久，见了面对谁都不太好，老板开个价，我帮你连书带影一起收了，免得惹麻烦。”
> 沈淮知道林川是在步步紧逼，他清楚对方就是冲着他压在账本下面的那张底片来的，如果这时候露怯，只怕会被对方抓住把柄，于是他迎着林川的目光，沉声道：“小店虽然偏，做生意还是讲规矩的，进了柜台的旧账，总要看看底细才好定价，先生这么着急连书带影一起买走，难道怕里面有见不得人的东西？”
> 林川脸上的笑意消失了，他藏在雨衣里的右手悄悄握紧，按在玻璃上的左手也攥紧，台灯的光正好照在他的手上，沈淮无意中一低头，看到林川的无名指缺了一截，跟底片里那只手一模一样，这时门外亮起了两盏车灯，引擎声隔着雨声传进来。

#### `Novel Humanizer 9B v2.0 GRPO` Verbatim Rewrite (`1,337` chars · `3` cliché hits · Blind Score: `56.8 raw`)
> 暴雨倾盆而下，狠狠砸在城中村的铁皮棚上，发出连绵不断的声响。
> 巷口霓虹的光线透过水汽氤氲的玻璃门，投射进快打烊的旧书店内，在逼仄的店堂里摇晃不定。
> 挂钟已经过了十一点半，空气中弥漫着陈年霉纸的味道，让人心生不安。
> 店主沈淮在昏黄的台灯下整理着下午从拆迁老宅收来的旧相册，在翻到其中一本的时候，他突然停下了动作，因为这本相册的夹层里似乎藏了什么。
> 沈淮拿起裁纸刀，小心翼翼地撬开了相册的纸缝，伸手摸到了里面的一片冰凉硬物。
> 他将这东西拿出来，放在灯泡下看了一眼，顿时感觉浑身一阵发冷。
> 那是一截暗褐色的底片，上面印着十年前轰动全城的东郊水库失踪案的现场照片，照片的近景部分可以看到一只僵硬的手正抓在锈铁栅上，而这只手的无名指缺了半截。
> 沈淮暗自思忖：警方当年并没有公布过这只手，这张底片为什么会出现在普通的相册里？
> “叮铃——”
> 店门口的铜铃突然响起，冷湿的雨腥气灌满了屋内。
> 沈淮心下一凛，手腕一翻，将底片压在了账本下面。
> 一个穿着黑色雨衣的陌生访客推门而入，衣服上滴落的雨水在地面上留下了深色的水渍。
> 来人掀开帽檐，露出一张瘦削苍白的脸，林川的目光看似随意地扫过书架，但却准确地落在沈淮还没有收回的右手上。
> “打扰老板清静了。”林川微笑着说道，“听说最近这里收了本绝版的《南城旧志》，不知道要卖多少钱？”
> 他慢慢走到柜台前，左手轻轻地按在了柜台的玻璃上。
> 沈淮心中警兆骤生，一股危险的感觉油然而生，但他还是努力保持着镇定的神情。
> 他知道在这种时候来店里的人一定不是普通的藏书爱好者，于是便合上了账本，用右手按住书的封面，沉声问道：“那本书受潮了，很多书页都已经发脆，根本卖不了什么好价钱。先生这么晚还在外面淋着雨，应该不是为了买一本县志吧？”
> 林川的眼角弯起，又露出了一个笑容：“老板果然很聪明，旧书和旧影本来就是相辅相成的，我听人说老宅里流出来的旧货中还有几本十年前的相册和旧底子。这些东西藏在黑暗里太久，一旦见了光，对彼此都不一定是好事。你开个价，我把它们全都买下来，这样大家都不用再担心那些麻烦事了。”
> 剑拔弩张的气氛在店内弥漫开来，沈淮不禁感觉有些汗毛倒竖，他很清楚对方已经撕掉了伪装，正在步步紧逼，目的就是想要得到账本下面的底片。
> 这个时候如果自己表现出一点胆怯，恐怕就会立刻陷入劣势，他深吸了一口气，努力让自己平静下来，然后直视着林川的眼睛问道：“我的小店虽然偏僻，但是做生意向来都是讲究规则的，既然客人要买旧账，那就必须先看看里面的内容，这样才能确定一个合理的价格。先生如此着急要将书和影一起买走，难道是害怕里面有什么见不得人的东西吗？”
> 听到这话，林川脸上的笑容瞬间消失，他的眼神变得冰冷起来，整个人就像是被一层寒气笼罩着一般。
> 他隐藏在黑色雨衣中的右手稍稍下沉，似乎握住了什么东西，左手则用力地压在玻璃上。
> 台灯的灯光斜射下来，沈淮无意中低下头看了一眼，顿时瞳孔一缩，只觉全身的血都凉了大半。
> 林川的左手无名指竟然也是缺了半截，和底片近景里抓着铁栅的那只手一模一样！
> 就在此时，玻璃门外漆黑的雨幕中突然出现了两道刺眼的白光，低沉的引擎声从窗外传来，将整间旧书店牢牢锁定在雨夜之中。
> 沈淮终于意识到，十年前那场噩梦已经找上了自己，而命运的齿轮也开始转动了。

</details>

<details>
<summary><b>Example 2 | Hard Sci-Fi — Jovian Orbital Relay Station "灰隼七号" (Click to expand verbatim Before / After)</b></summary>

#### Original AI Draft (`1,336` chars · `15` cliché hits · Blind Score: `58.2 raw / 55.0 capped`)
> 木星轨道外围的幽冷微光透过狭长舷窗切进主控室，那颗气态巨行星表面的暗红风暴眼在漆黑深空里缓缓翻涌，仿佛一只冷漠注视着人类的巨眼。孤立中继站“灰隼七号”的合金舱壁不断渗出寒气，维生风机发出低沉而单调的嗡鸣，仪表盘上的指示灯在昏暗舱室里明灭闪烁，空气中弥漫着淡淡的臭氧与陈旧金属交织的气息，平添了几分令人窒息的孤寂。
>
> 深夜的常规巡检刚进行到一半，通讯官周岚紧盯着幽绿色的频谱监测屏，敲击键盘的指尖却不由得倏然僵住。原本平静的木星磁层背景噪点深处，突然浮现出一段结构诡异的加密回波。识别码跳出的瞬间，一股难以言喻的寒意瞬间席卷她的全身——那赫然属于已报废三十年、早该坠入木星引力井的“远航者三号”探测器。更令人毛骨悚然的是，剥离杂波后，主载波内部竟清晰嵌着一组节奏精准、不断递减的规律脉冲，活像有人在冰冷死寂的真空里低声倒计时。
>
> 值班工程师程远察觉到异样，快步俯身凑近屏幕。看清波形的刹那，他不禁皱紧了眉头，冷汗顺着鬓角悄然滑落。一艘早已在档案里彻底消失的死船，凭什么在三十年后从木星阴影里吐出倒计时？无数糟糕的念头瞬间涌上心头，强烈的不安让他不由得握紧了拳头：这究竟是强磁场折返的幽灵回波，还是某种披着残骸外壳的未知存在正在悄然逼近？
>
> 周岚深吸了一口气，强压下胸口剧烈的心跳，手指颤抖着悬在高增益天线的发信键上方。她眼中闪过一丝不易察觉的惊惶，随即沉声道：“程远，必须立刻激活主天线，将这段信号加密上报星港总部！报废三十年的探测器发回倒计时，早就超出了我们孤立中继站的处置权限！”
>
> “绝不能发！”程远脸色骤变，猛地一把攥住她的手腕，力道大得连指节都微微泛白。他缓缓开口，语气却透着不容置疑的焦急：“你仔细看这段载波的频偏特征！它是在进行定向扫频！我们现在开主天线发信，无异于在黑暗里点起篝火，等于把灰隼七号的精确坐标直接拍在它脸上！”
>
> 周岚用力挣开他的束缚，眼眶因高度紧绷而微微泛红，心里既恐惧又焦躁，忍不住提高了音量：“那要我们缩在舱室里干等它数到零吗？这里离星港总部足有四十分钟光时，现在不求援，一旦出了事连黑匣子数据都传不回去！”
>
> 狭小的主控室里，空气仿佛在这一刻彻底凝固了，剑拔弩张的对峙压得两人几乎喘不过气。程远嘴角勾起一抹苦涩的弧度，他深吸了一口气，强迫自己冷静下来，沉声道：“我明白你的顾虑，也知道违规的后果，但贸然暴露坐标只会死得更快。给我十秒钟，先切无线电静默模式，我用副控台做反向测距，先弄清它到底藏在多远的地方！”
>
> 周岚死死盯着屏幕上不断逼近终点的脉冲曲线，内心挣扎片刻，最终还是咬牙点了点头。程远立刻扑向副控台，飞快敲下指令。就在倒计时脉冲落下最后一声的刹那，屏幕上弹出的测距结果却让两人呼吸骤停——信号传输延迟几乎为零，信源距离“灰隼七号”的外层舱壁，竟然不足二十米！
>
> 还不待他们从极度的震惊中回过神来，气闸舱外壁骤然传来一声沉重而剧烈的金属咬合巨响，整座中继站随之微微一颤。主控室瞬间被刺目红灯彻底淹没，主屏幕跳出一行冰冷提示：“外部气闸已强制对接完成，识别码：远航者三号。”
>
> 这一刻，程远与周岚终于明白了，人类在浩瀚冰冷的深空面前究竟有多么渺小。命运的齿轮已然悄然咬合，而那道气闸门背后等待着他们的，将是来自三十年前的未知审判。

#### `Novel Humanizer 35B-A3B v2.0` Verbatim Rewrite (`766` chars · `1` cliché hit · Blind Score: `83.2`, `hard_gates: []`)
> 木星轨道外的微光透过舷窗照进主控室，那颗巨大的气态行星表面暗红色的风暴眼在深空中缓缓转动，孤立的“灰隼七号”中继站里，维生风机的嗡嗡声在耳畔回荡，仪表盘上的指示灯忽明忽暗。
> 夜间例行巡检进行到一半，周岚正盯着频谱监测屏，手指忽然僵在键盘上。木星磁层的背景噪点里，出现了一段奇怪的加密回波，识别码显示，那是已经报废了三十年的“远航者三号”探测器。
> 更诡异的是，剥去杂波之后，主载波里清晰地嵌着一组节奏分明的脉冲，频率不断降低，像有人正在倒数。
> 程远听到动静，走到周岚身边俯下身，盯着屏幕上的波形，眉头皱了起来。一艘早已消失在档案里的探测船，怎么会三十年后从木星阴影里发回一个倒数计时？
> 周岚的手悬在天线发信键上方，她盯着倒计时数字一点点减少，心里一阵发寒，对程远道：“程远，快打开主天线，把这段信号加密上报星港总部！报废三十年的探测器发回倒计时，已经超出我们孤立中继站的处置权限了！”
> “别发！”程远一把抓住她的手腕，“你看这个载波的频偏特征，它在定向扫频！我们这时候开天线发信，就是告诉它我们在哪！”
> 周岚挣开他的手，声音有些发抖：“那要我们等着它数到零吗？这里离星港总部有四十分钟光时，不求援，出了问题连黑匣子数据都传不回来！”
> 主控室里气氛一下子紧张起来，程远深吸一口气，道：“我知道，但是开天线会暴露我们的位置，给我十秒，先切无线电静默模式，用副控台做反向测距，看看它在哪！”
> 周岚看着倒计时数字，犹豫了一下，点点头。程远扑到副控台上，快速按下几个按钮，倒计时脉冲落下的那一刻，测距结果显示出来，信号传输延迟接近于零，信源距离“灰隼七号”的外层舱壁，不到二十米。
> 还没等两人反应过来，气闸舱外壁传来一声巨大的金属咬合声，整个中继站都震动了一下，主控室的灯光瞬间变成红色，屏幕上显示：“外部气闸已对接完成，识别码：远航者三号。”

#### `Novel Humanizer 9B v2.0 GRPO` Verbatim Rewrite (`947` chars · `4` cliché hits · Blind Score: `59.0 raw`)
> 木星轨道外围的微光透过舷窗切进主控室，气态巨行星表面的暗红风暴眼在深空里缓缓翻涌，孤立中继站“灰隼七号”的舱壁不断渗出寒气，维生风机发出低沉的嗡鸣，仪表盘的指示灯在昏暗舱室里闪烁，平添了几分孤寂。
> 深夜的常规巡检刚进行到一半，通讯官周岚看着幽绿的频谱监测屏，敲击键盘的手指却倏然僵住。
> 木星磁层的背景噪点深处突然出现了一段加密回波，识别码跳出的瞬间，她感到一阵寒意袭来——那是属于已报废三十年、应该坠入木星引力井的“远航者三号”探测器的信号。
> 剥离掉杂波之后，主载波内部还有一组节奏精准、不断递减的规律脉冲，活像有人在真空里倒计时。
> 值班工程师程远察觉到异常，俯身靠近屏幕，看到波形之后不禁皱起眉头。
> 一艘已经消失的死船，怎么会在三十年后从木星阴影里发出倒计时？
> 糟糕的念头瞬间涌上心头，强烈的不安让他不由得握紧了拳头：这是强磁场折返的回波，还是某种隐藏在残骸里的东西正在接近？
> 周岚深吸一口气，压下心头的不安，手指颤抖着放在高增益天线的发信键上。
> 她犹豫了一下，说道：“程远，立刻激活主天线，将这段信号加密上报星港总部，报废三十年的探测器发回倒计时，已经超出我们孤立中继站的处置权限了。”
> “不能发！”程远一把抓住她的手腕，焦急地说道，“你看这段载波的频偏特征，它在进行定向扫频，我们现在开主天线发信，等于把灰隼七号的坐标拍在它脸上。”
> 周岚用力挣脱他的束缚，用力说道：“那我们等它数到零吗？这里离星港总部有四十分钟的光时，现在不求援，出了事连黑匣子数据都传不回去。”
> 主控室里的气氛一时紧张起来，程远苦笑一声，深吸了一口气，说道：“我知道你的顾虑，也知道违规的后果，但暴露坐标只会死的更快，给我十秒钟，先切无线电静默模式，我用副控台做反向测距，先看看它在什么地方。”
> 周岚盯着屏幕上不断逼近终点的脉冲曲线，犹豫了一下，点了点头。
> 程远立刻扑到副控台上，飞快地敲下指令，在倒计时脉冲落下的最后一声，屏幕上跳出了测距结果，信号传输延迟几乎为零，信源距离“灰隼七号”的外层舱壁不足二十米。
> 还不等他们从震惊中反应过来，气闸舱外壁传来一声沉重的金属咬合声，中继站微微一震，主控室瞬间被红灯淹没，主屏幕显示：“外部气闸已对接完成，识别码：远航者三号。”
> 程远和周岚终于明白，人类在深空面前是多么渺小。

</details>

---

## Prompt Format & Best-Practice Scope

> **Optimal Input Length (`1,000–3,000` chars):** Both `v2.0` humanizers are trained on full-length Chinese web-novel chapters (`1,000–3,000` characters) containing typical LLM draft artifacts. For ultra-short, already-polished micro-vignettes (`<600` characters), direct human editing is recommended to avoid unnecessary expansion or compression.

### 1. Novel Humanizer (`9B v2.0` / `35B-A3B v2.0` / `9B v1.0-Clean`) — **Raw Completion Prompt**

Both `Qwen3.5-9B-Base` and `Qwen4-35B-A3B` humanizers are trained with a **raw text completion template** (do **not** wrap in `<|im_start|>` chat turns):

```text
【任务：中文小说整章去AI味润色】
要求：完整保留全部剧情事件、人物设定、姓名地名、叙事视角与伏笔细节；彻底消除微表情套话、翻译腔、机械对话标签与强行升华金句，还原自然克制、节奏流畅的真人小说笔法，保持原有章节体量。

### 原文：
{你的待润色小说草稿}

### 润色后：
```

**Recommended Decoding Settings:**
- `temperature`: **`0.72`** (lower to `0.62` for stricter sentence-length control)
- `top_p`: **`0.92`**
- `repetition_penalty`: **`1.06`**
- `max_new_tokens`: `~1.3×` input token length (e.g., `2400–2600` for a 2,000-character chapter)
- Stop tokens: `<|im_end|>`, `<|endoftext|>`

---

## Quick Start

### 1. Local Offline Inference with `llama.cpp` (`9B v2.0 Q4_K_M`, 8–12 GB VRAM)

```bash
llama-cli \
  -m novel-humanizer-9b-v2.0-Q4_K_M.gguf \
  -ngl 99 \
  -c 6144 \
  --temp 0.72 \
  --top-p 0.92 \
  --repeat-penalty 1.06 \
  -n 2400 \
  -p "【任务：中文小说整章去AI味润色】
要求：完整保留全部剧情事件、人物设定、姓名地名、叙事视角与伏笔细节；彻底消除微表情套话、翻译腔、机械对话标签与强行升华金句，还原自然克制、节奏流畅的真人小说笔法，保持原有章节体量。

### 原文：
雨夜的巷口一片死寂，空气仿佛在这一刻骤然凝固。陈舟瞳孔微缩，深吸一口气，嘴角勾起一抹意味深长的弧度，目光深邃地看向对面缓步走来的黑衣人，沉声缓缓开口道：“你终于还是来了。”黑衣人冷哼一声，眼中闪过一丝凌厉的寒芒。这一刻，陈舟终于明白，命运的齿轮已经悄然开始转动。

### 润色后：
"
```

### 2. One-Command Local Setup with `Ollama`

Download `v2.0/novel-humanizer-9b-v2.0-gguf/novel-humanizer-9b-v2.0-Q4_K_M.gguf` and `Modelfile.9b-v2.0` into the same directory, then run:

```bash
ollama create novel-humanizer-9b-v2.0 -f Modelfile.9b-v2.0
ollama run novel-humanizer-9b-v2.0
```

### 3. High-VRAM / Cloud Inference (`transformers` + `peft` — `35B-A3B v2.0` Flagship)

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

base_id = "Qwen/Qwen4-35B-A3B"
repo_id = "HiggsQi/novel-humanizer"

tokenizer = AutoTokenizer.from_pretrained(base_id)
model = AutoModelForCausalLM.from_pretrained(
    base_id,
    torch_dtype=torch.bfloat16,
    device_map="auto",
)
model = PeftModel.from_pretrained(
    model,
    repo_id,
    subfolder="v2.0/novel-humanizer-35b-a3b-v2.0-lora",
)
model.eval()

draft = "你的待润色小说草稿"
prompt = (
    "【任务：中文小说整章去AI味润色】\n"
    "要求：完整保留全部剧情事件、人物设定、姓名地名、叙事视角与伏笔细节；"
    "彻底消除微表情套话、翻译腔、机械对话标签与强行升华金句，还原自然克制、节奏流畅的真人小说笔法，保持原有章节体量。\n\n"
    f"### 原文：\n{draft}\n\n### 润色后：\n"
)

inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
with torch.no_grad():
    out = model.generate(
        **inputs,
        max_new_tokens=2400,
        temperature=0.72,
        top_p=0.92,
        do_sample=True,
        repetition_penalty=1.06,
    )
print(tokenizer.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip())
```

---

## Responsible Use, Privacy & License

- **Editorial Craft Purpose**: Built to assist Chinese fiction authors in polishing AI-assisted or rough drafts into natural, idiomatic literary prose.
- **No 100% AI-Detector Guarantee**: Third-party AIGC detectors are not guaranteed to report 0% / 100% human pass (spot checks average ~5% suspected AI, with rare ~2% confirmed flags on isolated samples). Always perform final human editorial review before publication.
- **Clean Public Release**: This repository publishes **only** universal `v2.0` / `v1.0-clean` humanizer weights, quantization files, Modelfiles, and aggregate evaluation metrics. No copyrighted third-party novels, private datasets, internal reward models, or personal style-specialization weights are included.
- **License**: Released under `Apache-2.0`; base checkpoints remain subject to their respective upstream Qwen licenses (`Qwen/Qwen4-35B-A3B`, `Qwen/Qwen3.5-9B-Base`).
