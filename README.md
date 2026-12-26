<p align="center">
  <a href="https://www.seavik.site/"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1020px)" srcset="https://raw.githubusercontent.com/Seavik168/Seavik168/571ed1725e367f40da412f7c498b538766b03141/assets/studio/desk-mobile.svg">
    <img src="https://raw.githubusercontent.com/Seavik168/Seavik168/571ed1725e367f40da412f7c498b538766b03141/assets/studio/desk.svg" alt="Mao Seavik · Software Engineer · Phnom Penh, Cambodia" width="100%">
  </picture></a>
</p>

<p align="center">
  <samp><a href="https://www.seavik.site/">Portfolio</a> · <a href="https://www.seavik.site/resume/Mao%20Seavik_Resume.pdf">Résumé</a> · <a href="https://www.linkedin.com/in/mao-seavik">LinkedIn</a> &nbsp; <a href="https://huggingface.co/Maoseavik">Hugging&nbsp;Face</a> · <a href="https://www.seavik.site/#contact">Contact</a></samp> · <b><a href="./README.km.md">ភាសាខ្មែរ</a></b>
</p>

**សួស្តី! I’m Seavik.** I study computer science at Norton University in Phnom Penh. I build web apps in TypeScript and Python and write native Mac apps in Swift.

In Cambodia, customers often send shops payment screenshots by chat. But what if two orders come with the same receipt? That’s one of the cases I’m working on in [ChhlatAI](https://github.com/Seavik168/ChhlatAI).

<p align="center">
  <a href="https://github.com/Seavik168/ChhlatAI/blob/1b92fd07817c4461bd2cb2db4c2d2eaac2599ad8/backend/app/services/payments.py#L511-L527"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1020px)" srcset="./assets/studio/receipt-mobile.svg?v=2">
    <img src="./assets/studio/receipt.svg?v=2" alt="ChhlatAI checks two orders, spots a reused KHQR reference and flags the second order for review." width="100%">
  </picture></a>
</p>

<p align="center">
  <a href="https://www.seavik.site/#about"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1020px)" srcset="./assets/studio/stats-mobile.svg">
    <img src="./assets/studio/stats.svg" alt="GitHub contributions, active days, longest streak and highest daily count over the last 52 complete weeks." width="100%">
  </picture></a>
</p>

<p align="center"><sub>52 weeks · Updated Sundays · <a href="#github-activity">Chart&nbsp;↓</a></sub></p>

### Timeline

<p align="center">
  <a href="https://www.seavik.site/#trainings"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1020px)" srcset="./assets/studio/timeline-mobile.svg">
    <img src="./assets/studio/timeline.svg" alt="2024, Norton University. April 2026, SalaIT. September, AgriSystem team lead. October, KRU IT Solution internship completed. November, KramaIsland release." width="100%">
  </picture></a>
</p>

I led a team of four at Norton University’s AI competition. We built **AgriSystem** so farmers could describe crop symptoms in Khmer or English. During my [backend internship](https://www.seavik.site/certificates/1.pdf) at KRU IT Solution and ETEC Center, I designed MySQL tables and wrote Laravel APIs for a travel platform.

### Selected projects

<p>
  <img align="right" src="./assets/profile/chhlatai-stack.svg" width="91" height="20" alt="TypeScript, React, FastAPI, PostgreSQL" title="TypeScript · React · FastAPI · PostgreSQL">
  <img align="left" src="./assets/profile/chhlatai-small.svg" width="20" height="20" alt="">
  <strong><a href="https://github.com/Seavik168/ChhlatAI">ChhlatAI</a></strong><br>
  Cambodian shops can take orders, issue KHQR invoices and check payments in one inbox. The <a href="https://github.com/Seavik168/ChhlatAI/blob/1b92fd07817c4461bd2cb2db4c2d2eaac2599ad8/backend/app/services/payments.py#L511-L527">receipt checker</a> compares the amount and recipient with the order and looks for a reused payment reference.
</p>

<p>
  <img align="right" src="./assets/profile/agrisystem-stack.svg" width="91" height="20" alt="Python, Flask, PyTorch, Flutter" title="Python · Flask · PyTorch · Flutter">
  <img align="left" src="./assets/profile/agrisystem-small.svg" width="20" height="20" alt="">
  <strong><a href="https://github.com/CHHORNGL/Project_Assignment">AgriSystem</a></strong><br>
  Our crop health app explains which symptoms support each possible diagnosis. The <a href="https://github.com/CHHORNGL/Project_Assignment/blob/8514f5abb90a731728cbd4831096ea691d557096/backend/app/services/rule_engine.py#L434-L495">Python scoring code</a> also lowers a disease’s score when a farmer explicitly rules out a symptom. See the <a href="https://github.com/CHHORNGL/Project_Assignment/blob/8514f5abb90a731728cbd4831096ea691d557096/docs/rule_based_diagnosis_engine_design.md">decision rules</a>.
</p>

<p>
  <img align="right" src="./assets/profile/kramaisland-stack.svg" width="91" height="20" alt="Swift, SwiftUI, AppKit, Core Audio" title="Swift · SwiftUI · AppKit · Core Audio">
  <img align="left" src="./assets/profile/kramaisland-small.svg" width="20" height="20" alt="">
  <strong><a href="https://github.com/Seavik168/KramaIsland">KramaIsland</a></strong><br>
  I built music controls, a timer and clipboard history into the MacBook notch. A transparent <a href="https://github.com/Seavik168/KramaIsland/blob/93f1554bc173d0154c429c49849e2a2e0503fd56/architecture/runtime.md#why-the-window-and-the-island-have-different-sizes">AppKit panel</a> lets clicks outside the visible controls reach the app underneath. <a href="https://github.com/Seavik168/KramaIsland/releases/latest">Latest release ↗</a>
</p>

### Inside ChhlatAI

A screenshot alone can’t confirm a payment. In the [order service](https://github.com/Seavik168/ChhlatAI/blob/1b92fd07817c4461bd2cb2db4c2d2eaac2599ad8/backend/app/services/orders.py#L164-L203), an order stays pending until the bank confirms the transaction. A mismatch goes to staff for review.

<p align="center">
  <a href="https://github.com/Seavik168/ChhlatAI/blob/1b92fd07817c4461bd2cb2db4c2d2eaac2599ad8/backend/app/services/orders.py#L164-L203"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1020px)" srcset="./assets/studio/flow-mobile.svg">
    <img src="./assets/studio/flow.svg" alt="A failed receipt check goes to staff. If the receipt passes, the bank can confirm payment, report no match, or leave the order pending." width="100%">
  </picture></a>
</p>

### GitHub activity

<p align="center">
  <a href="https://www.seavik.site/#about"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1020px)" srcset="./assets/studio/activity-mobile.svg">
    <img src="./assets/studio/activity.svg" alt="Daily GitHub contributions for 52 complete weeks, from Sunday to Saturday. Darker dots indicate more contributions." width="100%">
  </picture></a>
</p>

[Explore individual days](https://www.seavik.site/#about) · [Chart source](./tools/activity.py) · [Weekly refresh](https://github.com/Seavik168/Seavik168/actions/workflows/profile.yml)

### Languages by file count

<p align="center">
  <picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1020px)" srcset="./assets/studio/languages-mobile.svg">
    <img src="./assets/studio/languages.svg" alt="Source files in four languages across the featured projects. Python 324, TypeScript 178, Swift 78, Dart 34." width="100%">
  </picture>
</p>

<details>
<summary>File counts and source revisions</summary>

Snapshot from 25 December 2026. Counts include <code>.py</code>, <code>.ts</code>, <code>.tsx</code>, <code>.swift</code> and <code>.dart</code> files, including tests and teammates’ work. Each project links to the revision counted.

| Project | Python | TypeScript | Swift | Dart |
| --- | ---: | ---: | ---: | ---: |
| [ChhlatAI](https://github.com/Seavik168/ChhlatAI/tree/1b92fd07817c4461bd2cb2db4c2d2eaac2599ad8) | 102 | 58 | 0 | 0 |
| [AgriSystem](https://github.com/CHHORNGL/Project_Assignment/tree/8514f5abb90a731728cbd4831096ea691d557096) | 222 | 120 | 8 | 34 |
| [KramaIsland](https://github.com/Seavik168/KramaIsland/tree/93f1554bc173d0154c429c49849e2a2e0503fd56) | 0 | 0 | 70 | 0 |

</details>

### Get in touch

Working on Khmer-language software, payment systems or macOS apps? [Send me a note](https://www.seavik.site/#contact) or [connect on LinkedIn](https://www.linkedin.com/in/mao-seavik).

<details>
<summary><samp>$ open phnom-penh.svg</samp></summary>

[![Phnom Penh at sunset](./phnom-penh.svg)](https://www.seavik.site/)

</details>
