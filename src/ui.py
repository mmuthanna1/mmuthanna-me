"""Interface words for the home and portfolio pages, one list per language.

The CV texts are not here: they are in src/content/*.json, word for word as Muhammed wrote them.
"""

KEYS = ('h1 intro cta campaigns more_than google_unit google_text ig_unit ig_text fb_unit fb_text '
        'imp_unit tt_text sc_text k_visits k_imp k_buy k_chat k_spend _shot two t1 t2 all cv pf home '
        'videos views v1 v2 v3 e1 e2 e3 brands end_text wa msg pdf close').split()
# numbers: google, instagram, facebook, tiktok, snapchat, then the three client videos
UI = {
'en': (['34.5K','450','1.9M','290K','1M','300K','90K','20K'], [
 'Digital marketing and paid ads','I run your ads on Google, Instagram, Facebook, TikTok and Snapchat, and I film the videos for them.','Get a free consultation','Campaigns I ran','More than',
 'visits from Google Search','Search ads for a Saudi company, one full year.','purchases','Sales and retargeting campaigns for an online store.','people reached','And more than 3K conversations started from the ads.',
 'impressions','And more than 1.2K recorded conversions in one month.','Awareness campaigns over about 3 months.','Visits','Impressions','Purchases per campaign','Conversations per campaign','Daily spend','View screenshot',
 'Two lines of work','Marketing and content','Business systems and automation','Everything','CV','Portfolio','Home',
 'Videos I filmed','views','One reel for a martial arts coach','First 3 videos for a calligrapher','First reel for a new creator','The strangest Turkish breakfast','An Ottoman calligrapher in his studio','A trip through Kayseri',
 'Brands I designed for','Send me a link to your account or store on WhatsApp.','Message me on WhatsApp','Hello Muhammed, I would like a free consultation. Here is my account: ','Save as PDF','Close']),
'ar': (['34.5 ألف','450','1.9 مليون','290 ألف','1 مليون','300 ألف','90 ألف','20 ألف'], [
 'تسويق إلكتروني وإعلانات ممولة','أدير إعلاناتك على قوقل وإنستقرام وفيسبوك وتيك توك وسناب شات، وأصور فيديوهاتها.','احصل على استشارة مجانية','حملات أدرتها','أكثر من',
 'زيارة من بحث قوقل','إعلانات بحث لشركة سعودية، سنة كاملة.','عملية شراء','حملات مبيعات وإعادة استهداف لمتجر إلكتروني.','شخص مستهدف','وأكثر من 3 آلاف محادثة بدأت من الإعلانات.',
 'ظهور لجمهور مستهدف','وأكثر من 1.2 ألف تحويل مسجل في شهر واحد.','حملات وعي استمرت حوالي 3 أشهر.','الزيارات','مرات الظهور','المشتريات في كل حملة','المحادثات في كل حملة','الصرف اليومي','شاهد اللقطة',
 'خطان في عملي','التسويق والمحتوى','أنظمة الأعمال والأتمتة','الكل','السيرة الذاتية','أعمالي','الرئيسية',
 'فيديوهات صورتها','مشاهدة','ريل واحد لمدرب فنون قتالية','أول 3 فيديوهات لخطاط','أول ريل لصانع محتوى جديد','أغرب فطور تركي','خطاط عثماني في مرسمه','مغامرة مدينة قيصري',
 'علامات صممت لها','أرسل رابط حسابك أو متجرك على واتساب.','كلمني على واتساب','السلام عليكم محمد، أريد استشارة مجانية. هذا رابط حسابي: ','احفظها PDF','إغلاق']),
'tr': (['34,5 bin','450','1,9 milyon','290 bin','1 milyon','300 bin','90 bin','20 bin'], [
 'Dijital pazarlama ve ücretli reklamlar','Google, Instagram, Facebook, TikTok ve Snapchat reklamlarınızı yönetiyor, videolarını çekiyorum.','Ücretsiz danışmanlık alın','Yönettiğim kampanyalar','En az',
 'Google aramasından ziyaret','Suudi bir şirket için arama reklamları, tam bir yıl.','satın alma','Bir online mağaza için satış ve yeniden hedefleme kampanyaları.','kişiye ulaşıldı','Reklamlardan başlayan 3 binden fazla görüşme.',
 'gösterim','Bir ayda kaydedilen 1,2 binden fazla dönüşüm.','Yaklaşık 3 ay süren bilinirlik kampanyaları.','Ziyaretler','Gösterimler','Kampanya başına satın alma','Kampanya başına görüşme','Günlük harcama','Ekran görüntüsü',
 'İki çalışma alanım','Pazarlama ve içerik','İş sistemleri ve otomasyon','Tümü','CV','Portföy','Ana sayfa',
 'Çektiğim videolar','görüntülenme','Bir dövüş sanatları antrenörü için tek reel','Bir hattat için ilk 3 video','Yeni bir içerik üreticisi için ilk reel','En tuhaf Türk kahvaltısı','Atölyesinde bir Osmanlı hattatı','Kayseri gezisi',
 'Tasarım yaptığım markalar','Hesabınızın veya mağazanızın linkini WhatsApp’tan gönderin.','WhatsApp’tan yazın','Merhaba Muhammed, ücretsiz danışmanlık almak istiyorum. Hesabım: ','PDF olarak kaydet','Kapat']),
'ru': (['34,5 тыс.','450','1,9 млн','290 тыс.','1 млн','300 тыс.','90 тыс.','20 тыс.'], [
 'Цифровой маркетинг и платная реклама','Веду вашу рекламу в Google, Instagram, Facebook, TikTok и Snapchat и снимаю для неё видео.','Получить бесплатную консультацию','Кампании, которые я вёл','Более',
 'переходов из поиска Google','Поисковая реклама для саудовской компании, целый год.','покупок','Кампании на продажи и ретаргетинг для интернет-магазина.','человек охвачено','И более 3 тыс. диалогов, начатых из рекламы.',
 'показов','И более 1,2 тыс. зафиксированных конверсий за месяц.','Кампании на узнаваемость, около 3 месяцев.','Переходы','Показы','Покупки по кампаниям','Диалоги по кампаниям','Расход по дням','Скриншот',
 'Два направления работы','Маркетинг и контент','Бизнес-системы и автоматизация','Всё','Резюме','Портфолио','Главная',
 'Видео, которые я снял','просмотров','Один рилс для тренера по единоборствам','Первые 3 видео для каллиграфа','Первый рилс для нового автора','Самый необычный турецкий завтрак','Османский каллиграф в мастерской','Поездка по Кайсери',
 'Бренды, для которых я делал дизайн','Пришлите ссылку на ваш аккаунт или магазин в WhatsApp.','Написать в WhatsApp','Здравствуйте, Мухаммед! Хочу бесплатную консультацию. Мой аккаунт: ','Сохранить в PDF','Закрыть']),
'es': (['34,5 mil','450','1,9 M','290 mil','1 M','300 mil','90 mil','20 mil'], [
 'Marketing digital y publicidad de pago','Gestiono tus anuncios en Google, Instagram, Facebook, TikTok y Snapchat, y grabo sus vídeos.','Pide una consulta gratuita','Campañas que he gestionado','Más de',
 'visitas desde la búsqueda de Google','Anuncios de búsqueda para una empresa saudí, un año completo.','compras','Campañas de ventas y retargeting para una tienda online.','personas alcanzadas','Y más de 3 mil conversaciones iniciadas desde los anuncios.',
 'impresiones','Y más de 1,2 mil conversiones registradas en un mes.','Campañas de notoriedad durante unos 3 meses.','Visitas','Impresiones','Compras por campaña','Conversaciones por campaña','Gasto diario','Ver captura',
 'Dos líneas de trabajo','Marketing y contenido','Sistemas de negocio y automatización','Todo','CV','Portafolio','Inicio',
 'Vídeos que he grabado','visualizaciones','Un reel para un entrenador de artes marciales','Los 3 primeros vídeos de un calígrafo','El primer reel de un nuevo creador','El desayuno turco más raro','Un calígrafo otomano en su taller','Un viaje por Kayseri',
 'Marcas para las que he diseñado','Envíame el enlace de tu cuenta o tienda por WhatsApp.','Escríbeme por WhatsApp','Hola, Muhammed. Quiero una consulta gratuita. Esta es mi cuenta: ','Guardar en PDF','Cerrar']),
'fr': (['34,5 k','450','1,9 M','290 k','1 M','300 k','90 k','20 k'], [
 'Marketing digital et publicité payante','Je gère vos publicités sur Google, Instagram, Facebook, TikTok et Snapchat, et je tourne leurs vidéos.','Demander une consultation gratuite','Campagnes que j’ai gérées','Plus de',
 'visites depuis la recherche Google','Annonces de recherche pour une entreprise saoudienne, une année complète.','achats','Campagnes de vente et de reciblage pour une boutique en ligne.','personnes touchées','Et plus de 3 000 conversations lancées depuis les publicités.',
 'impressions','Et plus de 1 200 conversions enregistrées en un mois.','Campagnes de notoriété sur environ 3 mois.','Visites','Impressions','Achats par campagne','Conversations par campagne','Dépense quotidienne','Voir la capture',
 'Deux domaines de travail','Marketing et contenu','Systèmes métier et automatisation','Tout','CV','Portfolio','Accueil',
 'Vidéos que j’ai tournées','vues','Un reel pour un coach d’arts martiaux','Les 3 premières vidéos d’un calligraphe','Le premier reel d’un nouveau créateur','Le petit déjeuner turc le plus étrange','Un calligraphe ottoman dans son atelier','Un voyage à Kayseri',
 'Marques pour lesquelles j’ai créé des visuels','Envoyez-moi le lien de votre compte ou boutique sur WhatsApp.','M’écrire sur WhatsApp','Bonjour Muhammed, je souhaite une consultation gratuite. Voici mon compte : ','Enregistrer en PDF','Fermer']),
'zh': (['3.45万','450','190万','29万','100万','30万','9万','2万'], [
 '数字营销与付费广告','我负责管理您在 Google、Instagram、Facebook、TikTok 和 Snapchat 上的广告，并拍摄广告视频。','免费咨询','我管理过的广告','超过',
 '次来自 Google 搜索的访问','为一家沙特公司投放搜索广告，历时一整年。','笔购买','为一家网店投放的销售与再营销广告。','人触达','另有超过 3000 次由广告发起的对话。',
 '次展示','一个月内另有超过 1200 次记录转化。','持续约 3 个月的品牌认知广告。','访问','展示','各广告系列的购买数','各广告系列的对话数','每日花费','查看截图',
 '两个工作方向','营销与内容','业务系统与自动化','全部','简历','作品集','首页',
 '我拍摄的视频','次观看','为一位武术教练制作的一条短视频','为一位书法家制作的前 3 条视频','为一位新创作者制作的第一条短视频','最特别的土耳其早餐','奥斯曼书法家的工作室','开塞利之旅',
 '我为其做过设计的品牌','请通过 WhatsApp 把您的账号或店铺链接发给我。','通过 WhatsApp 联系我','您好 Muhammed，我想免费咨询。我的账号：','保存为 PDF','关闭']),
'ja': (['3.45万','450','190万','29万','100万','30万','9万','2万'], [
 'デジタルマーケティングと広告運用','Google、Instagram、Facebook、TikTok、Snapchat の広告を運用し、広告動画も撮影します。','無料相談を申し込む','運用した広告キャンペーン','実績',
 '件以上の Google 検索からの訪問','サウジアラビア企業の検索広告、1年間。','件以上の購入','オンラインストアの販売とリターゲティング広告。','人以上にリーチ','広告から始まった会話は 3,000 件以上。',
 '回以上の表示','1か月で記録されたコンバージョンは 1,200 件以上。','約3か月間の認知向上キャンペーン。','訪問','表示','キャンペーン別の購入数','キャンペーン別の会話数','1日の広告費','画面を見る',
 '2つの仕事の軸','マーケティングとコンテンツ','業務システムと自動化','すべて','履歴書','実績','ホーム',
 '撮影した動画','回再生','武道コーチのリール1本','書道家の最初の動画3本','新しいクリエイターの最初のリール','いちばん変わったトルコの朝食','工房のオスマン書道家','カイセリの旅',
 'デザインを担当したブランド','アカウントやストアのリンクを WhatsApp で送ってください。','WhatsApp で連絡する','こんにちは、Muhammed さん。無料相談を希望します。アカウント：','PDF で保存','閉じる']),
'de': (['34,5 Tsd.','450','1,9 Mio.','290 Tsd.','1 Mio.','300 Tsd.','90 Tsd.','20 Tsd.'], [
 'Digitales Marketing und bezahlte Werbung','Ich betreue Ihre Anzeigen auf Google, Instagram, Facebook, TikTok und Snapchat und drehe die Videos dazu.','Kostenlose Beratung anfragen','Kampagnen, die ich betreut habe','Mehr als',
 'Besuche über die Google-Suche','Suchanzeigen für ein saudisches Unternehmen, ein ganzes Jahr.','Käufe','Verkaufs- und Retargeting-Kampagnen für einen Onlineshop.','erreichte Personen','Dazu mehr als 3.000 Gespräche, die über Anzeigen begannen.',
 'Impressionen','Dazu mehr als 1.200 erfasste Conversions in einem Monat.','Bekanntheitskampagnen über rund 3 Monate.','Besuche','Impressionen','Käufe pro Kampagne','Gespräche pro Kampagne','Tägliche Ausgaben','Screenshot ansehen',
 'Zwei Arbeitsbereiche','Marketing und Content','Geschäftssysteme und Automatisierung','Alles','Lebenslauf','Portfolio','Startseite',
 'Videos, die ich gedreht habe','Aufrufe','Ein Reel für einen Kampfsporttrainer','Die ersten 3 Videos für einen Kalligrafen','Das erste Reel für einen neuen Creator','Das ungewöhnlichste türkische Frühstück','Ein osmanischer Kalligraf in seinem Atelier','Eine Reise durch Kayseri',
 'Marken, für die ich gestaltet habe','Schicken Sie mir den Link zu Ihrem Konto oder Shop per WhatsApp.','Per WhatsApp schreiben','Hallo Muhammed, ich möchte eine kostenlose Beratung. Mein Konto: ','Als PDF speichern','Schließen']),
'pt': (['34,5 mil','450','1,9 M','290 mil','1 M','300 mil','90 mil','20 mil'], [
 'Marketing digital e publicidade paga','Faço a gestão dos seus anúncios no Google, Instagram, Facebook, TikTok e Snapchat, e filmo os vídeos.','Pedir consulta gratuita','Campanhas que geri','Mais de',
 'visitas a partir da pesquisa Google','Anúncios de pesquisa para uma empresa saudita, um ano completo.','compras','Campanhas de vendas e retargeting para uma loja online.','pessoas alcançadas','E mais de 3 mil conversas iniciadas nos anúncios.',
 'impressões','E mais de 1,2 mil conversões registadas num mês.','Campanhas de notoriedade durante cerca de 3 meses.','Visitas','Impressões','Compras por campanha','Conversas por campanha','Gasto diário','Ver captura',
 'Duas áreas de trabalho','Marketing e conteúdo','Sistemas de negócio e automação','Tudo','CV','Portefólio','Início',
 'Vídeos que filmei','visualizações','Um reel para um treinador de artes marciais','Os 3 primeiros vídeos de um calígrafo','O primeiro reel de um novo criador','O pequeno-almoço turco mais estranho','Um calígrafo otomano no seu ateliê','Uma viagem por Kayseri',
 'Marcas para as quais criei design','Envie-me o link da sua conta ou loja pelo WhatsApp.','Fale comigo no WhatsApp','Olá, Muhammed. Gostaria de uma consulta gratuita. A minha conta: ','Guardar em PDF','Fechar']),
'it': (['34,5 mila','450','1,9 mln','290 mila','1 mln','300 mila','90 mila','20 mila'], [
 'Marketing digitale e pubblicità a pagamento','Gestisco i tuoi annunci su Google, Instagram, Facebook, TikTok e Snapchat e ne giro i video.','Richiedi una consulenza gratuita','Campagne che ho gestito','Più di',
 'visite dalla ricerca Google','Annunci di ricerca per un’azienda saudita, un anno intero.','acquisti','Campagne di vendita e retargeting per un negozio online.','persone raggiunte','E più di 3 mila conversazioni avviate dagli annunci.',
 'impression','E più di 1,2 mila conversioni registrate in un mese.','Campagne di notorietà per circa 3 mesi.','Visite','Impression','Acquisti per campagna','Conversazioni per campagna','Spesa giornaliera','Vedi schermata',
 'Due aree di lavoro','Marketing e contenuti','Sistemi aziendali e automazione','Tutto','CV','Portfolio','Home',
 'Video che ho girato','visualizzazioni','Un reel per un coach di arti marziali','I primi 3 video per un calligrafo','Il primo reel per un nuovo creator','La colazione turca più strana','Un calligrafo ottomano nel suo studio','Un viaggio a Kayseri',
 'Marchi per cui ho creato grafiche','Mandami il link del tuo account o negozio su WhatsApp.','Scrivimi su WhatsApp','Ciao Muhammed, vorrei una consulenza gratuita. Il mio account: ','Salva in PDF','Chiudi']),
'nl': (['34,5K','450','1,9 mln','290K','1 mln','300K','90K','20K'], [
 'Digitale marketing en betaalde advertenties','Ik beheer je advertenties op Google, Instagram, Facebook, TikTok en Snapchat en film de video’s ervoor.','Vraag gratis advies aan','Campagnes die ik beheerde','Meer dan',
 'bezoeken via Google Zoeken','Zoekadvertenties voor een Saoedisch bedrijf, een heel jaar.','aankopen','Verkoop- en retargetingcampagnes voor een webshop.','mensen bereikt','En meer dan 3.000 gesprekken gestart vanuit de advertenties.',
 'vertoningen','En meer dan 1.200 geregistreerde conversies in één maand.','Bekendheidscampagnes van ongeveer 3 maanden.','Bezoeken','Vertoningen','Aankopen per campagne','Gesprekken per campagne','Uitgaven per dag','Bekijk screenshot',
 'Twee werkgebieden','Marketing en content','Bedrijfssystemen en automatisering','Alles','Cv','Portfolio','Home',
 'Video’s die ik filmde','weergaven','Eén reel voor een vechtsportcoach','De eerste 3 video’s voor een kalligraaf','De eerste reel voor een nieuwe maker','Het vreemdste Turkse ontbijt','Een Ottomaanse kalligraaf in zijn atelier','Een reis door Kayseri',
 'Merken waarvoor ik ontwierp','Stuur me de link naar je account of webshop via WhatsApp.','Stuur een WhatsApp','Hallo Muhammed, ik wil graag gratis advies. Mijn account: ','Opslaan als pdf','Sluiten']),
'id': (['34,5 ribu','450','1,9 juta','290 ribu','1 juta','300 ribu','90 ribu','20 ribu'], [
 'Pemasaran digital dan iklan berbayar','Saya mengelola iklan Anda di Google, Instagram, Facebook, TikTok, dan Snapchat, serta merekam videonya.','Dapatkan konsultasi gratis','Kampanye yang saya kelola','Lebih dari',
 'kunjungan dari Google Penelusuran','Iklan pencarian untuk perusahaan Arab Saudi, satu tahun penuh.','pembelian','Kampanye penjualan dan retargeting untuk toko online.','orang dijangkau','Dan lebih dari 3 ribu percakapan yang dimulai dari iklan.',
 'tayangan','Dan lebih dari 1,2 ribu konversi tercatat dalam satu bulan.','Kampanye kesadaran merek selama sekitar 3 bulan.','Kunjungan','Tayangan','Pembelian per kampanye','Percakapan per kampanye','Pengeluaran harian','Lihat tangkapan layar',
 'Dua bidang kerja','Pemasaran dan konten','Sistem bisnis dan otomasi','Semua','CV','Portofolio','Beranda',
 'Video yang saya rekam','penayangan','Satu reel untuk pelatih bela diri','3 video pertama untuk seorang kaligrafer','Reel pertama untuk kreator baru','Sarapan Turki paling aneh','Kaligrafer Utsmani di studionya','Perjalanan di Kayseri',
 'Merek yang saya buatkan desain','Kirim tautan akun atau toko Anda lewat WhatsApp.','Hubungi saya di WhatsApp','Halo Muhammed, saya ingin konsultasi gratis. Ini akun saya: ','Simpan sebagai PDF','Tutup']),
'ko': (['3.45만','450','190만','29만','100만','30만','9만','2만'], [
 '디지털 마케팅과 유료 광고','Google, Instagram, Facebook, TikTok, Snapchat 광고를 운영하고 광고 영상도 직접 촬영합니다.','무료 상담 받기','운영한 광고 캠페인','실적',
 '회 이상 Google 검색 방문','사우디 기업의 검색 광고, 1년간 운영.','건 이상 구매','온라인 스토어의 판매 및 리타기팅 캠페인.','명 이상 도달','광고에서 시작된 대화 3천 건 이상.',
 '회 이상 노출','한 달 동안 기록된 전환 1,200건 이상.','약 3개월간 진행한 인지도 캠페인.','방문','노출','캠페인별 구매','캠페인별 대화','일일 지출','화면 캡처 보기',
 '두 가지 업무 분야','마케팅과 콘텐츠','비즈니스 시스템과 자동화','전체','이력서','포트폴리오','홈',
 '직접 촬영한 영상','회 조회','무술 코치를 위한 릴스 1편','캘리그래퍼의 첫 영상 3편','신규 크리에이터의 첫 릴스','가장 특이한 튀르키예 아침 식사','작업실의 오스만 캘리그래퍼','카이세리 여행',
 '디자인을 맡은 브랜드','계정이나 스토어 링크를 WhatsApp으로 보내 주세요.','WhatsApp으로 문의하기','안녕하세요 Muhammed 님, 무료 상담을 원합니다. 제 계정: ','PDF로 저장','닫기']),
'hi': (['34.5 हज़ार','450','19 लाख','2.9 लाख','10 लाख','3 लाख','90 हज़ार','20 हज़ार'], [
 'डिजिटल मार्केटिंग और पेड विज्ञापन','मैं Google, Instagram, Facebook, TikTok और Snapchat पर आपके विज्ञापन चलाता हूँ और उनके वीडियो शूट करता हूँ।','मुफ़्त सलाह लें','मेरे चलाए हुए अभियान','से अधिक',
 'Google खोज से विज़िट','एक सऊदी कंपनी के लिए सर्च विज्ञापन, पूरा एक साल।','ख़रीदारियाँ','एक ऑनलाइन स्टोर के लिए बिक्री और रीटार्गेटिंग अभियान।','लोगों तक पहुँच','विज्ञापनों से 3 हज़ार से अधिक बातचीत भी शुरू हुई।',
 'इंप्रेशन','एक महीने में 1.2 हज़ार से अधिक दर्ज कन्वर्ज़न भी।','लगभग 3 महीने चले जागरूकता अभियान।','विज़िट','इंप्रेशन','हर अभियान की ख़रीदारियाँ','हर अभियान की बातचीत','रोज़ का ख़र्च','स्क्रीनशॉट देखें',
 'काम के दो क्षेत्र','मार्केटिंग और कंटेंट','बिज़नेस सिस्टम और ऑटोमेशन','सभी','सीवी','पोर्टफ़ोलियो','होम',
 'मेरे शूट किए वीडियो','व्यूज़','एक मार्शल आर्ट कोच के लिए एक रील','एक सुलेखक के पहले 3 वीडियो','एक नए क्रिएटर की पहली रील','सबसे अनोखा तुर्की नाश्ता','अपने स्टूडियो में उस्मानी सुलेखक','कायसेरी की यात्रा',
 'जिन ब्रांडों के लिए डिज़ाइन किया','अपने अकाउंट या स्टोर का लिंक WhatsApp पर भेजें।','WhatsApp पर संदेश भेजें','नमस्ते Muhammed, मुझे मुफ़्त सलाह चाहिए। मेरा अकाउंट: ','PDF में सेव करें','बंद करें']),
'fa': (['34.5 هزار','450','1.9 میلیون','290 هزار','1 میلیون','300 هزار','90 هزار','20 هزار'], [
 'بازاریابی دیجیتال و تبلیغات پولی','تبلیغات شما را در گوگل، اینستاگرام، فیسبوک، تیک‌تاک و اسنپ‌چت مدیریت می‌کنم و ویدیوهایش را می‌سازم.','مشاوره رایگان بگیرید','کمپین‌هایی که مدیریت کردم','بیش از',
 'بازدید از جستجوی گوگل','تبلیغات جستجو برای یک شرکت سعودی، یک سال کامل.','خرید','کمپین‌های فروش و بازهدف‌گیری برای یک فروشگاه اینترنتی.','نفر مخاطب هدف','و بیش از 3 هزار گفتگو که از تبلیغات شروع شد.',
 'نمایش','و بیش از 1.2 هزار تبدیل ثبت‌شده در یک ماه.','کمپین‌های آگاهی از برند، حدود 3 ماه.','بازدیدها','نمایش‌ها','خرید در هر کمپین','گفتگو در هر کمپین','هزینه روزانه','دیدن تصویر حساب',
 'دو حوزه کاری','بازاریابی و محتوا','سیستم‌های کسب‌وکار و اتوماسیون','همه','رزومه','نمونه‌کارها','خانه',
 'ویدیوهایی که ساختم','بازدید','یک ریلز برای مربی هنرهای رزمی','سه ویدیوی اول برای یک خوشنویس','اولین ریلز برای یک تولیدکننده محتوای تازه‌کار','عجیب‌ترین صبحانه ترکی','خوشنویس عثمانی در کارگاهش','سفر به قیصریه',
 'برندهایی که برایشان طراحی کردم','لینک حساب یا فروشگاهتان را در واتساپ بفرستید.','پیام در واتساپ','سلام محمد، مشاوره رایگان می‌خواهم. این حساب من است: ','ذخیره PDF','بستن']),
}
for _l, (_n, _t) in UI.items():
    assert len(_n) == 8 and len(_t) == len(KEYS), (_l, len(_n), len(_t), len(KEYS))
UI = {l: dict(zip(KEYS, t), n=n) for l, (n, t) in UI.items()}

# ---------------------------------------------------------------- figures
# Read from the ad account screenshots and checked by arithmetic (27 to 28 December 2026).
FIG = dict(total=6_000_000, reach=1_900_000, imp_fb=5_000_000, chats=3000, clicks=30_000, imp_g=331_000, buys=460,
           sales=20_000, imp_tt=290_000, conv=1290, imp_sc=1_000_000, vv=95_800, v1=300_000, v2=90_000, v3=20_000,
           own=1_000_000, month=457_000, reel=192_000)
_F = {'en': ('K', 'M', '.'), 'ar': (' ألف', ' مليون', '.'), 'tr': (' bin', ' milyon', ','), 'ru': (' тыс.', ' млн', ','),
      'es': (' mil', ' M', ','), 'fr': (' k', ' M', ','), 'de': (' Tsd.', ' Mio.', ','), 'pt': (' mil', ' M', ','),
      'it': (' mila', ' mln', ','), 'nl': ('K', ' mln', ','), 'id': (' ribu', ' juta', ','), 'fa': (' هزار', ' میلیون', '.'),
      'zh': ('万',), 'ja': ('万',), 'ko': ('만',), 'hi': (' हज़ार', ' लाख', '.')}


def num(l, v):
    f = _F[l]
    if len(f) == 1:
        return f'{v / 1e4:g}{f[0]}' if v >= 1e4 else str(v)
    if v < 1e4:
        return str(v)
    big = 1e5 if l == 'hi' else 1e6
    x, unit = (v / big, f[1]) if v >= big else (v / 1e3, f[0])
    return f'{x:g}'.replace('.', f[2]) + unit


# His decision, 28 December 2026: no explaining sentences under the figures, only the figure and what it counts.
_T2 = {
'en': ['recorded sales', 'SAR'],
'ar': ['مبيعات مسجلة', 'ريال'],
'tr': ['kayıtlı satış', 'riyal'],
'ru': ['продаж', 'SAR'],
'es': ['en ventas registradas', 'SAR'],
'fr': ['de ventes enregistrées', 'SAR'],
'zh': ['记录销售额', 'SAR'],
'ja': ['記録された売上', 'SAR'],
'de': ['erfasster Umsatz', 'SAR'],
'pt': ['em vendas registadas', 'SAR'],
'it': ['di vendite registrate', 'SAR'],
'nl': ['geregistreerde verkopen', 'SAR'],
'id': ['penjualan tercatat', 'SAR'],
'ko': ['기록된 매출', 'SAR'],
'hi': ['दर्ज बिक्री', 'SAR'],
'fa': ['فروش ثبت\u200cشده', 'ریال سعودی'],
}
for _l, _u in UI.items():
    _u['n'] = {k: num(_l, v) for k, v in FIG.items()}
    _u['sales_unit'], _u['cur'] = _T2[_l]
UI['ja']['views'], UI['ko']['views'] = '回以上の再生', '회 이상 조회'

# His decision, 28 December 2026: the site is about content creation and marketing, in that order.
_T3 = {
'en': ('Content creation and marketing', 'Content creation', 'Marketing', 'I film your videos and run your ads on Google, Instagram, Facebook, TikTok and Snapchat.', 'To Ankara by high-speed train', 'How Turkish simit is made'),
'ar': ('صناعة محتوى وتسويق', 'صناعة المحتوى', 'التسويق', 'أصور فيديوهاتك، وأدير إعلاناتك على قوقل وإنستقرام وفيسبوك وتيك توك وسناب شات.', 'إلى أنقرة بالقطار السريع', 'طريقة السميت التركي'),
'tr': ('İçerik üretimi ve pazarlama', 'İçerik üretimi', 'Pazarlama', 'Videolarınızı çekiyor, Google, Instagram, Facebook, TikTok ve Snapchat reklamlarınızı yönetiyorum.', 'Hızlı trenle Ankara’ya', 'Türk simidi nasıl yapılır'),
'ru': ('Создание контента и маркетинг', 'Создание контента', 'Маркетинг', 'Снимаю ваши видео и веду рекламу в Google, Instagram, Facebook, TikTok и Snapchat.', 'В Анкару на скоростном поезде', 'Как делают турецкий симит'),
'es': ('Creación de contenido y marketing', 'Creación de contenido', 'Marketing', 'Grabo tus vídeos y gestiono tus anuncios en Google, Instagram, Facebook, TikTok y Snapchat.', 'A Ankara en tren de alta velocidad', 'Cómo se hace el simit turco'),
'fr': ('Création de contenu et marketing', 'Création de contenu', 'Marketing', 'Je filme vos vidéos et je gère vos publicités sur Google, Instagram, Facebook, TikTok et Snapchat.', 'À Ankara en train à grande vitesse', 'Comment on fait le simit turc'),
'zh': ('内容创作与营销', '内容创作', '营销', '我为您拍摄视频，并在 Google、Instagram、Facebook、TikTok 和 Snapchat 上投放广告。', '乘高铁去安卡拉', '土耳其芝麻圈的做法'),
'ja': ('コンテンツ制作とマーケティング', 'コンテンツ制作', 'マーケティング', '動画を撮影し、Google、Instagram、Facebook、TikTok、Snapchat の広告を運用します。', '高速鉄道でアンカラへ', 'トルコのシミットの作り方'),
'de': ('Content-Erstellung und Marketing', 'Content-Erstellung', 'Marketing', 'Ich drehe Ihre Videos und betreue Ihre Anzeigen auf Google, Instagram, Facebook, TikTok und Snapchat.', 'Mit dem Schnellzug nach Ankara', 'So wird türkischer Simit gemacht'),
'pt': ('Criação de conteúdo e marketing', 'Criação de conteúdo', 'Marketing', 'Filmo os seus vídeos e faço a gestão dos seus anúncios no Google, Instagram, Facebook, TikTok e Snapchat.', 'A Ancara no comboio de alta velocidade', 'Como se faz o simit turco'),
'it': ('Creazione di contenuti e marketing', 'Creazione di contenuti', 'Marketing', 'Giro i tuoi video e gestisco i tuoi annunci su Google, Instagram, Facebook, TikTok e Snapchat.', 'Ad Ankara con il treno ad alta velocità', 'Come si fa il simit turco'),
'nl': ('Contentcreatie en marketing', 'Contentcreatie', 'Marketing', 'Ik film je video’s en beheer je advertenties op Google, Instagram, Facebook, TikTok en Snapchat.', 'Met de hogesnelheidstrein naar Ankara', 'Hoe Turkse simit wordt gemaakt'),
'id': ('Pembuatan konten dan pemasaran', 'Pembuatan konten', 'Pemasaran', 'Saya merekam video Anda dan mengelola iklan Anda di Google, Instagram, Facebook, TikTok, dan Snapchat.', 'Ke Ankara dengan kereta cepat', 'Cara membuat simit Turki'),
'ko': ('콘텐츠 제작과 마케팅', '콘텐츠 제작', '마케팅', '영상을 촬영하고 Google, Instagram, Facebook, TikTok, Snapchat 광고를 운영합니다.', '고속열차로 앙카라까지', '튀르키예 시미트 만드는 법'),
'hi': ('कंटेंट निर्माण और मार्केटिंग', 'कंटेंट निर्माण', 'मार्केटिंग', 'मैं आपके वीडियो शूट करता हूँ और Google, Instagram, Facebook, TikTok और Snapchat पर आपके विज्ञापन चलाता हूँ।', 'हाई-स्पीड ट्रेन से अंकारा', 'तुर्की सिमित कैसे बनता है'),
'fa': ('تولید محتوا و بازاریابی', 'تولید محتوا', 'بازاریابی', 'ویدیوهای شما را می\u200cسازم و تبلیغات شما را در گوگل، اینستاگرام، فیسبوک، تیک\u200cتاک و اسنپ\u200cچت مدیریت می\u200cکنم.', 'به آنکارا با قطار سریع\u200cالسیر', 'طرز تهیه سیمیت ترکی'),
}
for _l, _u in UI.items():
    _u.update(zip('h1 t1 t2 intro e4 e5'.split(), _T3[_l]))

# Title of the tools part of the CV.
for _l, _t in {'en': 'Tools', 'ar': 'الأدوات', 'tr': 'Araçlar', 'ru': 'Инструменты', 'es': 'Herramientas', 'fr': 'Outils', 'zh': '工具', 'ja': 'ツール', 'de': 'Werkzeuge', 'pt': 'Ferramentas', 'it': 'Strumenti', 'nl': 'Tools', 'id': 'Alat', 'ko': '도구', 'hi': 'टूल', 'fa': 'ابزارها'}.items():
    UI[_l]['tools'] = _t
