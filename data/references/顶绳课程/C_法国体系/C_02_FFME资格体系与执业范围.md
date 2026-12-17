# C_02_FFME 资格体系与执业范围（法国联邦侧）

| 项目 | 内容 |
|---|---|
| 机构 | FFME — Fédération Française de la Montagne et de l'Escalade（法国登山与攀岩联合会） |
| 来源 URL | 见每条条文标注 |
| 抓取日期 | 2026-10-14 |
| 抓取状态 | HTTP 200（唯一失败：https://www.ffme.fr/fiche-formation/ → HTTP 500 Internal Server Error） |
| 等级 | ①机构官方（全部来自 ffme.fr 官网正文） |

> ⚠️ 全部法文原文下方附中文翻译。表格内法文同列翻译。

---

## 1. FFME 资格阶梯总览（联邦侧）

| 层级 | 资格名 | 类型 | 训练时长 | 最低年龄 | 抓取件行号 |
|---|---|---|---|---|---|
| 1 | `Initiateur SAE` | 联邦证书（志愿） | 35 h + 20 h 实践 | 15 岁 | `ffme_brevets_federaux.txt:1143-1192` |
| 2 | `Initiateur escalade` | 联邦证书（志愿） | 35 h + 35 h 实践 | 16 岁 | `ffme_brevets_federaux.txt:963-1015` |
| 3 | `Moniteur escalade sportive` | 联邦称号（BF1+BF2 累计） | — | — | 见 `ffme_brevets_federaux.txt:1130` 附近标题 |
| 4 | `CQP AESA` | 职业资格（RNCP40397） | 270 h（165 h 中心 + 105 h 交替） | 17 岁 | `ffme_cqp_aesa.txt` |
| 5 | `DEJEPS escalade` | 国家文凭（RNCP38890） | — | — | `ffme_dejeps.txt` |

---

## 2. `Initiateur SAE`（第一级联邦证书）

来源 URL：https://www.ffme.fr/escalade/formation-escalade/brevets-federaux-escalade/ · 等级① · 抓取件 `_raw\ffme\ffme_brevets_federaux.txt:1143-1192`

### 2.1 定位

> `C'est la première étape vers le diplôme d'initiateur escalade. L'initiateur SAE encadre en autonomie sur SAE.`

**中文**：这是通往「initiateur escalade」文凭的**第一步**。Initiateur SAE 可在**人工岩馆（SAE）独立带队**。

### 2.2 执业范围（可教什么）

> `L'attribution du brevet Initiateur SAE reconnaît à son titulaire les compétences pour encadrer en escalade sur SAE de type bloc et sur SAE avec points d'assurage, c'est à dire :
> • Surveiller la gestion de la sécurité de plusieurs cordées lors d'un créneau d'accès libre
> • Animer un groupe d'au moins 6 personnes
> • Développer les compétences des pratiquants jusqu'au niveau du passeport orange en appliquant les situations d'une progression type, dans une optique d'accession à l'autonomie`

**中文**：Initiateur SAE 证书授予持有者在「**抱石型 SAE**」与「**带保护点的 SAE**」上带攀岩的资格，也就是：
• 在**自由练习时段**看管**多条绳队**的安全
• 带一个**至少 6 人**的组
• 运用「标准进度（progression type）」的教学情境，把练习者的能力带到 **passeport orange（橙色护照）**水平，目标是让他走向自主

> ⚠️ **注意：Initiateur SAE 的执业范围是 SAE（人工岩馆），不包含自然岩场（SNE / falaise）。**

### 2.3 前置条件（逐字）

> `Pré-requis :
> • Âge : 15 ans minimum
> Sous couvert d'avoir satisfait aux autres conditions préalables, le candidat dans sa 16ème année pourra entrer en formation (partie théorique) mais ne pourra s'engager dans le stage pratique qu'à ses 16 ans acquis.
> • Niveau de pratique personnel : 5c en voie et 4c en bloc
> • Maîtrise des techniques de sécurité individuelles, en escalade de bloc, de vitesse et de difficulté sur SAE
> Ces exigences sont vérifiées au moyen de la présentation du passeport escalade orange ou supérieur.
> • Licence FFME en cours de validité
> • Expérience de co-encadrement de 15h attestée par le président du club
> • Être titulaire d'une attestation de 1er niveau de secourisme (PSC1 ou équivalent)`

**中文**：前置条件：
• 年龄：**最低 15 岁**。在满足其他前置条件的前提下，处于**第 16 年**的考生可以进入（理论部分）培训，但**必须满 16 岁**才能进入实践阶段。
• 个人练习水平：**线路 5c、抱石 4c**
• 掌握个人安全技术：SAE 上的抱石、速度、难度攀岩
  这些要求通过出示「**橙色或更高等级的 passeport escalade**」来核验。
• 持有有效的 FFME 执照
• 有 **15 小时共同带队经验**，由俱乐部主席出具证明
• 持有**一级急救证书**（PSC1 或等效）

### 2.4 实践阶段与继续教育

> `• durée minimale : 20h.`
> `• Durée : 7h minimum à effectuer tous les 4 ans pour renouveler son brevet fédéral d'initiateur SAE.`

**中文**：实践阶段**最少 20 小时**。/ 继续教育：**每 4 年至少完成 7 小时**以续期其 Initiateur SAE 联邦证书。

> `Avec l'accord de ses parents, l'initiateur qui n'a pas encore 18 ans, encadre sous la responsabilité d'un cadre diplômé ou du président du club.`

**中文**：经父母同意，**未满 18 岁**的 initiateur 在**持证干部或俱乐部主席的责任下**带队。

### 2.5 等价与免除

> `La FFME, via son département Emploi, Formation, Qualification, reconnait aux titulaires du CQP Animateur Escalade sur Structure Artificielle et des DEJEPS Perfectionnement sportifs mentions Escalade et Escalade en Milieux naturels l'équivalence avec le Brevet Fédéral Initiateur SAE sous condition d'être titulaire de la licence FFME en cours de validité.`

**中文**：FFME 通过其「就业·培训·资格」部门，承认 **CQP AESA** 持有者以及 **DEJEPS「perfectionnement sportif」escalade / escalade en milieux naturels** 两个方向持有者，与联邦 Initiateur SAE 证书**等效**，条件是持有有效的 FFME 执照。

> `La FFME, via son département Emploi, Formation, Qualification peut reconnaître une équivalence totale ou partielle entre le brevet fédéral d'initiateur SAE et les diplômes militaires escalade suivants pour lesquels le titulaire a fait la demande expresse de reconnaissance auprès de l'École Militaire de Haute-Montagne (EMHM) : • CEHM été (attestation de 150h d'encadrement • BQTM été (équivalence de la partie théorique du brevet fédéral d'initiateur SAE),`

**中文**：FFME 可承认以下**军事攀岩文凭**与联邦 Initiateur SAE 证书的全部或部分等效（须本人向**高山军事学校 EMHM** 提出明确承认申请）：• CEHM 夏季（需 150 小时带队证明）• BQTM 夏季（等效于联邦 Initiateur SAE 证书的**理论部分**）。

---

## 3. 🔴 `Initiateur escalade`（第二级，法国体系的核心分界资格）

来源 URL：https://www.ffme.fr/escalade/formation-escalade/brevets-federaux-escalade/ · 等级① · 抓取件 `_raw\ffme\ffme_brevets_federaux.txt:963-1015`

### 3.1 🔴 执业范围（可教什么 / 边界在哪）

> `L'initiateur escalade possède les compétences pour enseigner l'escalade et en organiser la pratique, sur SAE ou sur sites classés sportifs jusqu'au premier relais, c'est à dire :
> • Encadrer un groupe d'au moins 4 cordées en site sportif,
> • Développer les compétences des pratiquants jusqu'au niveau du passeport vert et du module de sécurité du passeport bleu, dans une optique d'accession à l'autonomie.`

**中文**：Initiateur escalade 具备在 SAE 或「被列为体育场地（sites classés sportifs）」的自然岩场**教授并组织**攀岩的资格，**且范围以「第一个保护站（jusqu'au premier relais）」为上限**，也就是：
• 在**体育岩场**带**至少 4 条绳队**
• 把练习者的能力带到 **passeport vert（绿色护照）**水平，**以及 passeport bleu（蓝色护照）的安全模块**水平，目标是让他走向自主

> 🔴 **这就是法国体系的资格分界线：越过「第一个保护站」，Initiateur escalade 就超出执业范围。**

### 3.2 定位与带队责任

> `L'initiateur peut gérer, en responsabilité, un groupe sur site sportif ou sur structure artificielle d'escalade (S.A.E.) : mur, pan ou bloc.`

**中文**：Initiateur 可以**负责任地**管理一个组：在体育岩场（site sportif），或在人工攀岩结构（SAE）：墙、斜板（pan）或抱石。

> `L'initiateur qui n'a pas encore 18 ans, peut encadrer sous la responsabilité d'un cadre diplômé ou du président du club.`

**中文**：**未满 18 岁**的 initiateur 可在**持证干部或俱乐部主席的责任下**带队。

### 3.3 🔴 前置技术门槛（这段是「谁该会什么」的最硬清单）

> `Pré-requis :
> • Âge : 16 ans minimum
> Sous couvert d'avoir satisfait aux autres conditions préalables, le candidat dans sa 17ème année pourra entrer en formation (partie théorique) mais ne pourra s'engager dans le stage pratique qu'à ses 17 ans acquis
> • Être titulaire du brevet d'initiateur SAE
> • Niveau de pratique personnel : 5c en voie et 5a en bloc (passeport vert)
> Maîtrise des techniques de sécurité individuelles : manœuvre de haut de voie, réchappe, relais, rappel. Ces exigences sont vérifiées au moyen de la présentation du module sécurité du passeport escalade bleu ou supérieur.
> • Licence FFME en cours de validité.
> • Présenter une liste de réalisations de 12 voies en falaise réalisées sur 3 sites naturels différents et d'un niveau 6a au moins.`

**中文**：前置条件：
• 年龄：**最低 16 岁**。在满足其他前置条件的前提下，处于**第 17 年**的考生可进入（理论部分）培训，但**必须满 17 岁**才能进入实践阶段
• 持有 **Initiateur SAE** 证书
• 个人练习水平：**线路 5c、抱石 5a（= passeport vert 绿级）**
• 🔴 **掌握个人安全技术：线路顶端操作（manœuvre de haut de voie）、脱离/逃生（réchappe）、保护站（relais）、绳降（rappel）。** 这些要求通过出示「**蓝色或更高等级的 passeport escalade 安全模块**」来核验。
• 持有有效的 FFME 执照
• 提交一份**攀登记录清单：12 条自然岩场线路，分布在 3 个不同的自然岩场，至少 6a 级别**

> ⚠️ 注意这个逻辑顺序：**「relais（保护站）」被列为「个人安全技术」，靠蓝级安全模块核验 —— 也就是说，想考这个证，先得自己会保护站。**

### 3.4 实践阶段

> `Stage pratique :
> • Avoir satisfait aux évaluations de la formation d'initiateur escalade
> • Avoir 17 ans au moins au premier jour du stage pratique
> • Être titulaire d'une attestation de 1er niveau de secourisme (PSC1 ou équivalent)
> • Posséder une licence FFME en cours de validité
> • Durée minimale : 35 h dont au moins 15 h sur site sportif.
> • Structure d'accueil : club FFME ou structure proposant une activité escalade sur site sportif.
> • Un tuteur est désigné par le président du club pour la durée du stage pratique.`

**中文**：实践阶段：
• 已通过 Initiateur escalade 培训的评估
• 实践阶段第一天至少 **17 岁**
• 持有一级急救证书（PSC1 或等效）
• 持有有效的 FFME 执照
• **最少 35 小时，其中至少 15 小时在体育岩场（site sportif）**
• 接收单位：FFME 俱乐部，或提供体育岩场攀岩活动的机构
• 由俱乐部主席为实践阶段指定一名**导师（tuteur）**

### 3.5 犯罪记录要求（逐字）

> `Le candidat devra fournir au département Emploi Formation Qualification un extrait de casier judiciaire n°3 datant de moins de 3 mois. Les personnes ayant déjà fait l'objet d'une condamnation pénale en France ou à l'étranger, à raison de faits constituant un manquement à l'honneur, à la probité ou aux bonnes mœurs, se verront refuser l'accès à la formation et au brevet.`

**中文**：考生须向「就业·培训·资格」部门提交**三个月内**的**第三号犯罪记录摘录**。凡在法国或境外因**违背荣誉、诚信或善良风俗**的事实而受过刑事判决者，将被**拒绝**参加培训与获得证书。

---

## 4. 🔴 `CQP AESA`（职业资格最低一级，明文排除保护站技术）

来源 URL：https://www.ffme.fr/escalade/formation-escalade/formation-professionnelle/cqp-aesa/ · 等级① · 抓取件 `_raw\ffme\ffme_cqp_aesa.txt`

### 4.1 定位与执业范围

> `Le Certificat de Qualification Professionnelle « Animateur d'Escalade sur Structure Artificielle » (CQP AESA) est une certification professionnelle enregistrée au Répertoire National des Certifications Professionnelles sous le numéro RNCP40397 jusqu'au 28/03/2028.`

**中文**：「人工攀岩结构攀岩领动员」职业资格证书（CQP AESA）是登记在**国家职业资格证书目录（RNCP）**中的职业认证，编号 **RNCP40397**，有效期至 **2028/03/28**。

> `Le CQP AESA permet à son titulaire d'encadrer contre rémunération en autonomie des activités d'escalade sur structures artificielles d'escalade, tout public en initiation.`

**中文**：CQP AESA 允许持有者**有偿、独立**地在**人工攀岩结构（SAE）**上带领攀岩活动，面向**所有公众的入门层面**。

> `Le titulaire du CQP AESA est un animateur professionnel de l'escalade, il encadre tous les publics de l'initiation jusqu'à l'autonomie sur SAE.`

**中文**：CQP AESA 持有者是**职业攀岩领动员**，在 **SAE** 上带领从入门到自主的所有公众。

### 4.2 🔴🔴 明文排除：不含岩壁上的保护站技术

来源 URL：https://www.ffme.fr/escalade/formation-escalade/formation-professionnelle/ · 等级① · 抓取件 `_raw\ffme\ffme_form_pro_autres.txt:262`

> `réalise de manière autonome des prestations de découverte, d'initiation et d'animation dans les disciplines de l'escalade auprès de tout public hors technique de relais en paroi ;`

**中文**：（CQP 持有者）可独立面向任何公众开展攀岩各分项的体验、入门与活动组织，**但不含「岩壁上的保护站技术」（hors technique de relais en paroi）**。

> 🔴 **这是法国官方文本中最接近「你不能教建站」的一句明文。**

### 4.3 认证结构

> `Bloc de Compétences 1 : Construire des séances d'initiation à l'escalade sur structure artificielle à destination de tous les publics`
> `Bloc de Compétences 2 : Conduire son parcours professionnel dans le domaine des activités physiques et sportives`

**中文**：能力块 1：**为所有公众设计人工岩结构上的攀岩入门课**。能力块 2：**在体育活动领域推进自己的职业路径**。

### 4.4 训练时长与费用（逐字）

> `La durée de la formation CQP AESA, en parcours complet, s'établit à 270 heures de formation, dont :
> 165 heures en centre de formation, dont 4 heures d'épreuves de certification
> 105 heures en structure d'alternance`

**中文**：CQP AESA 完整路径的培训时长为 **270 小时**，其中：**165 小时**在培训中心（含 **4 小时**认证考试）；**105 小时**在交替实训机构。

> `Le coût pédagogique de la formation est de 2805 € pour un parcours complet (soit 17€/heure).`

**中文**：完整路径的**教学费用为 2805 欧元**（即 **17 欧元/小时**）。

### 4.5 入学前置（逐字，含技术要求）

> `Vous devez justifier d'une expérience d'encadrement ou co-encadrement en escalade d'une durée de soixante quinze heures dans les trois dernières années, dont au moins cinquante heures dans la discipline difficulté.`

**中文**：须证明在**最近三年内**有 **75 小时**的攀岩带队或共同带队经验，其中**至少 50 小时**在**难度攀岩（difficulté）**分项。

> `Vous devez justifier d'un niveau technique vérifié par la réalisation d'un test comprenant 4 étapes :
> enchaîner un bloc de niveau 5c pour les femmes, et 6a pour les hommes, sur trois proposées.
> s'encorder ;
> assurer un autre candidat lors de ses essais dans les voies ;
> enchaîner sans point de repos ni chute deux voies de niveau 6b sur trois proposées ;`

**中文**：须证明技术水平，通过一个包含 **4 个步骤**的测试：
① 在三条候选抱石线路中**完攀**一条，女性 **5c**、男性 **6a** 级别；
② **系绳（s'encorder）**；
③ 在他人试线时**为其做保护（assurer）**；
④ 在三条候选线路中，**无休息点、无坠落地完攀**两条 **6b** 级别线路。

> `Le test technique est valable pour une durée de deux ans date à date.`

**中文**：该技术测试的有效期为**自通过之日起两年**。

### 4.6 VEP MSP（进入职业实践前的先决条件核验）

> `Ces compétences sont vérifiées en centre de formation lors d'une épreuve de VEP MSP qui consiste, pour le candidat, à encadrer une séance de découverte de l'escalade en moulinette d'une heure, puis à participer à un entretien de 30′ avec les évaluateurs.`

**中文**：这些能力在培训中心通过 **VEP MSP** 考试核验：考生须带一节**一小时的顶绳（moulinette）攀岩体验课**，然后参加 **30 分钟**考官面谈。

> `Le candidat dispose de deux passages pour cette épreuve de VEP MSP. S'il échoue à ces deux passages, il ne peut pas poursuivre la formation et se voit réorienter vers une autre session de formation.`

**中文**：该 VEP MSP 考试考生有**两次**机会。两次都失败则**不能继续**培训，会被转到另一期培训。

### 4.7 认证考试（三项）

> `Epreuve 1 relative au BC1 : rédaction d'un dossier portant sur la construction d'au moins 5 séances d'initiation à l'escalade sur SAE (bloc ou diff – 6 grimpeurs minimum), et conduite de l'une de ces séances en structure d'alternance (2h) suivie d'un entretien (30′) – 2h30`

**中文**：考试 1（对应 BC1）：撰写一份**至少 5 节 SAE 攀岩入门课**的设计档案（抱石或难度，**至少 6 名攀登者**），并在交替实训机构**实带其中一节课（2 小时）**，随后 **30 分钟**面谈 —— 共 2 小时 30 分。

> `Epreuve 2 relative au BC1 : réalisation d'un sauvetage en SAE (15′), suivie d'un entretien portant sur la réalisation du sauvetage et la prévention des dérives et des violences dans le sport (15′) et d'un entretien portant sur l'utilisation du matériel et des EPI (15′) – 45 minutes`

**中文**：考试 2（对应 BC1）：在 **SAE 上完成一次救援（15 分钟）**，随后进行关于「救援实施与体育中失范与暴力预防」的面谈（15 分钟）以及关于「器材与个人防护装备（EPI）使用」的面谈（15 分钟）—— 共 45 分钟。

> `Epreuve 3 relative au BC2 : présentation d'un projet professionnel (10′), suivie d'un entretien (20′) – 30 minutes`

**中文**：考试 3（对应 BC2）：陈述职业规划（10 分钟），随后面谈（20 分钟）—— 共 30 分钟。

---

## 5. 🔴 `DEJEPS escalade`（国家职业文凭，最高一级的收费教学范围）

来源 URL：https://www.ffme.fr/escalade/formation-escalade/formation-professionnelle/dejeps-escalade/ · 等级① · 抓取件 `_raw\ffme\ffme_dejeps.txt`

### 5.1 执业范围（逐字）

> `Le Diplôme d'état de la Jeunesse, de l'éducation populaire et des sports spécialité perfectionnement sportif, mention escalade (DEJEPS escalade) est un diplôme enregistré au Répertoire National des Certifications Professionnelles sous le numéro RNCP38890 jusqu'au 01/04/2029. Il est délivré par le Ministère en charge des sports, et permet à son titulaire d'enseigner contre rémunération l'escalade sur sites de bloc et sites classés sportifs jusqu'au premier relais situés à une altitude inférieure à 1500m et sur structures artificielles d'escalade (SAE).`

**中文**：「青年、大众教育与体育国家文凭，专项：运动提高，方向：攀岩」（DEJEPS escalade）是登记在**国家职业资格证书目录（RNCP）**中的文凭，编号 **RNCP38890**，有效期至 **2029/04/01**。由**体育主管部门**颁发，允许持有者**有偿**教授攀岩，范围是：**抱石场**、**海拔低于 1500m 且到第一个保护站为止的体育类岩场**、以及**人工攀岩结构（SAE）**。

> 🔴 **DEJEPS 的三重边界：① 抱石场 / ② 1500m 以下 / ③ 到第一个保护站为止。全部必须同时满足。**

### 5.2 🔴 技术测评的三主题（法国版「逐项技术清单」）

> `– Démontrer de la maîtrise des fondamentaux sécuritaires en escalade à partir de la réalisation d'un geste technique tiré au sort, pour chacun des trois thèmes suivants : nœuds (nœuds de jonction, autobloquants, encordement) ; aménagement du milieu (installation et sécurité d'un atelier) ; assurage (en situation de bloc, moulinette, escalade en tête, rappel simulé).`

**中文**：以**现场抽签**的技术动作，证明掌握攀岩安全基本功，**三个主题各一**：
- **绳结（nœuds）**：连接结（nœuds de jonction）、抓结/自锁结（autobloquants）、系绳（encordement）
- **场地布置（aménagement du milieu）**：一个「教学工位（atelier）」的**搭建与安全**
- **保护（assurage）**：**抱石**状态、**顶绳（moulinette）**状态、**先锋**状态、**模拟绳降**

### 5.3 教学实习与救援测评（逐字）

> `– Encadrer une séance d'initiation sur SNE d'une durée comprise entre 1h et 1h30 auprès de 6 à 10 pratiquants, puis à participer à un entretien de 30 minutes avec les évaluateurs.`

**中文**：在**自然岩场（SNE）**带一节**时长 1 小时至 1 小时 30 分**、面向 **6 至 10 名**练习者的入门课，然后参加 **30 分钟**考官面谈。

> `– Réaliser deux situations d'intervention de secours simulées sur une falaise d'une longueur de corde (situation de secours auprès d'un pratiquant de moins de 16 ans en difficulté en moulinette, et auprès d'un adulte en difficulté en tête), suivies d'une situation de mise en attente avec un déclenchement de secours.`

**中文**：在**一绳长的岩壁**上完成**两个模拟救援情境**：
- 对一名**顶绳（moulinette）受困的 16 岁以下**练习者施救
- 对一名**先锋（en tête）受困的成年人**施救
随后完成一个「**原地等待并启动求援**」的情境。

---

## 6. 法国体系资格边界一页速查

| 资格 | 场地范围 | 高度/绳长边界 | 明文排除 |
|---|---|---|---|
| `Initiateur SAE` | **仅 SAE**（墙 / 斜板 / 抱石） | — | 自然岩场 |
| `Initiateur escalade` | SAE + **体育类岩场（sites classés sportifs）** | **到第一个保护站（premier relais）为止** | 超过第一保护站的一切 |
| `CQP AESA` | **仅 SAE** | — | 🔴 `hors technique de relais en paroi`（不含岩壁保护站技术） |
| `DEJEPS escalade` | 抱石场 + 体育类岩场 + SAE | **海拔 < 1500m，到第一个保护站为止** | 1500m 以上；超过第一保护站 |
| `Aspirant-guide 1`（ENSA） | SAE 攀岩学校 + **入门岩场** + **体育类岩场** | — | 探险型岩壁（要到 AG3） |
| `Aspirant-guide 3`（ENSA） | 以上 + **非冰川接近的探险型岩壁（terrain d'aventure rocheux）** | — | — |
| `AMM`（ENSA/CNSNMM） | 无雪中山徒步 + 积雪山地徒步 | — | 官方课程描述中**完全不含攀岩** |

---

## 7. 本次抓取未能取到的 FFME 内容（查不到清单）

| 想找的东西 | 试过的 URL | 返回 |
|---|---|---|
| FFME 官方术语表 / glossaire | 全站 4135 个 URL 关键词扫描（`ffme_urls.kw.txt`） | **查不到**，无 glossaire / lexique 页面 |
| FFME 「cahier technique / documents techniques」 | sitemap 全量 + 关键词 `cahier, technique, document` | **查不到**，FFME 用的是 `Fiches techniques`（安全技术卡 PDF），不是 cahier technique |
| FFME 资格详情聚合页 | https://www.ffme.fr/fiche-formation/ | **HTTP 500 Internal Server Error**（唯一抓取失败项） |
| FFME 攀岩 CT（技术委员会）文件 | sitemap 关键词 `commission, CT, escalade` | 只找到 `Fiches techniques` 与 `Sécurité` 页，**无技术委员会公开文档** |
| `demi-cabestan`（意大利半扣）官方用法 | 全部 41 个 FFME 抓取件 | **零命中** |
| `tête de voie` 作为名词短语 | 全部 41 个 FFME 抓取件 | **零命中**（官方只用 `haut de voie`） |
| `nœud de chaise`（布林结）官方用法 | 全部 41 个 FFME 抓取件 | **零命中**（FFME 只推荐 `nœud en huit` 八字结） |
