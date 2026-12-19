# US LLC formation form (us-company-form.html). Runs inside build_pkgs.py after my_form_page.py and reuses its CSS (mf-*).
# Sends to netlify/functions/us-form.mjs. Strings: (en, ar, ms, zh); Malay and Chinese live in ms_strings.json / zh_strings.json.
UTX = [
 ("US company registration", "تسجيل شركة أمريكية", "Pendaftaran syarikat AS", "美国公司注册"),
 ("Register your US company", "سجّل شركتك الأمريكية", "Daftar syarikat AS anda", "注册您的美国公司"),
 ("Fill in this form with your company and owner details. We check your company name with the state and send you a confirmation. It takes about 10 minutes.",
  "املأ هذا النموذج ببيانات شركتك والمالكين. سنتحقق من توفّر اسم الشركة لدى الولاية ونرسل لك التأكيد. يستغرق نحو 10 دقائق.",
  "Isi borang ini dengan butiran syarikat dan pemilik anda. Kami menyemak nama syarikat anda dengan negeri berkenaan dan menghantar pengesahan kepada anda. Ia mengambil masa kira-kira 10 minit.",
  "请填写公司和所有者资料。我们会向州政府核查公司名称并向您发送确认。大约需要 10 分钟。"),
 ("We check your company name with the state", "نتحقق من اسم الشركة لدى الولاية", "Kami menyemak nama syarikat anda dengan negeri", "我们向州政府核查公司名称"),
 ("You confirm and pay your package", "تؤكد باقتك وتدفع", "Anda mengesahkan dan membayar pakej anda", "您确认并支付套餐"),
 ("We file your LLC and apply for the EIN", "نسجّل شركتك ونقدّم طلب الرقم الضريبي EIN", "Kami memfailkan LLC anda dan memohon EIN", "我们提交 LLC 注册并申请 EIN"),
 ("US state", "الولاية الأمريكية", "Negeri AS", "美国州"),
 ("Which state?", "أي ولاية؟", "Negeri mana?", "选择哪个州？"),
 ("New Mexico (recommended, no annual report)", "نيومكسيكو (موصى بها، بلا تقرير سنوي)", "New Mexico (disyorkan, tiada laporan tahunan)", "新墨西哥州（推荐，无需年报）"),
 ("Wyoming", "وايومنغ", "Wyoming", "怀俄明州"),
 ("Delaware", "ديلاوير", "Delaware", "特拉华州"),
 ("Another state, or not sure", "ولاية أخرى، أو لم أحدد بعد", "Negeri lain, atau belum pasti", "其他州，或尚未确定"),
 ("New Mexico has the lowest yearly cost and no annual report. Wyoming and Delaware cost more each year; we'll confirm the price in your quote.",
  "نيومكسيكو هي الأقل تكلفة سنوياً ولا تتطلب تقريراً سنوياً. وايومنغ وديلاوير تكلفتهما السنوية أعلى، وسنؤكد السعر في عرضك.",
  "New Mexico mempunyai kos tahunan paling rendah dan tiada laporan tahunan. Wyoming dan Delaware lebih mahal setiap tahun; kami akan mengesahkan harga dalam sebut harga anda.",
  "新墨西哥州每年费用最低且无需提交年报。怀俄明州和特拉华州的年度费用较高，我们会在报价中确认价格。"),
 ("Give us 3 names in order of preference. We use the first one that's available in your state. Every name ends with LLC.",
  "اكتب 3 أسماء حسب الأفضلية. نستخدم أول اسم متاح في ولايتك. ونضيف LLC إلى نهاية كل اسم تلقائياً.",
  "Beri kami 3 nama mengikut keutamaan. Kami menggunakan nama pertama yang tersedia di negeri anda. Setiap nama berakhir dengan LLC.",
  "请按优先顺序提供 3 个名称。我们会使用您所选州第一个可用的名称。每个名称都以 LLC 结尾。"),
 ("Your business", "نشاطك التجاري", "Perniagaan anda", "您的业务"),
 ("What will the company do?", "ما نشاط الشركة؟", "Apakah yang akan dilakukan oleh syarikat?", "公司将从事什么业务？"),
 ("How will you sell?", "كيف ستبيع؟", "Bagaimana anda akan menjual?", "您将如何销售？"),
 ("Services (consulting, software, design…)", "خدمات (استشارات، برمجيات، تصميم…)", "Perkhidmatan (perundingan, perisian, reka bentuk…)", "服务（咨询、软件、设计等）"),
 ("E-commerce with my own brand", "تجارة إلكترونية بعلامتي التجارية الخاصة", "E-dagang dengan jenama sendiri", "以自有品牌经营电商"),
 ("E-commerce reselling other brands", "تجارة إلكترونية بإعادة بيع علامات تجارية أخرى", "E-dagang menjual semula jenama lain", "电商转售其他品牌"),
 ("Trading / import and export", "تجارة / استيراد وتصدير", "Perdagangan / import dan eksport", "贸易 / 进出口"),
 ("Other / not sure yet", "أخرى / لم أحدد بعد", "Lain-lain / belum pasti", "其他 / 尚未确定"),
 ("Website or social media page (optional)", "الموقع الإلكتروني أو صفحة التواصل الاجتماعي (اختياري)", "Laman web atau halaman media sosial (pilihan)", "网站或社交媒体主页（可选）"),
 ("Do you need a business bank or payment account?", "هل تحتاج حساباً بنكياً أو حساب دفع للشركة؟", "Adakah anda memerlukan akaun bank atau akaun pembayaran perniagaan?", "您是否需要企业银行或收款账户？"),
 ("Yes", "نعم", "Ya", "是"),
 ("No", "لا", "Tidak", "否"),
 ("Not sure yet", "لم أحدد بعد", "Belum pasti", "尚未确定"),
 ("Bank and payment accounts (Wise, Payoneer, Airwallex, Stripe and others) are approved by each provider under its own rules and country list. We help with the application but can't guarantee approval.",
  "الحسابات البنكية وحسابات الدفع (Wise وPayoneer وAirwallex وStripe وغيرها) يوافق عليها كل مزوّد وفق شروطه وقائمة الدول لديه. نساعدك في الطلب لكن لا نضمن الموافقة.",
  "Akaun bank dan pembayaran (Wise, Payoneer, Airwallex, Stripe dan lain-lain) diluluskan oleh setiap penyedia mengikut peraturan dan senarai negaranya sendiri. Kami membantu permohonan tetapi tidak dapat menjamin kelulusan.",
  "银行和收款账户（Wise、Payoneer、Airwallex、Stripe 等）由各服务商按其自身规则和国家名单审批。我们协助申请，但无法保证获批。"),
 ("Owners (members)", "المالكون (الشركاء)", "Pemilik (ahli)", "所有者（成员）"),
 ("Number of owners", "عدد المالكين", "Bilangan pemilik", "所有者人数"),
 ("Owner", "المالك", "Pemilik", "所有者"),
 ("National ID number (optional)", "رقم الهوية الوطنية (اختياري)", "Nombor kad pengenalan (pilihan)", "身份证号码（可选）"),
 ("More than 6 owners? Tell us in the notes.", "أكثر من 6 مالكين؟ أخبرنا في الملاحظات.", "Lebih daripada 6 pemilik? Beritahu kami dalam nota.", "超过 6 位所有者？请在备注中告诉我们。"),
 ("Owner 1 is the responsible person on the EIN application with the IRS.", "المالك الأول هو الشخص المسؤول في طلب الرقم الضريبي EIN لدى مصلحة الضرائب الأمريكية (IRS).", "Pemilik 1 ialah orang yang bertanggungjawab dalam permohonan EIN dengan IRS.", "所有者 1 将作为向 IRS 申请 EIN 的负责人。"),
 ("A US company doesn't give a US visa or residency. Every US LLC has yearly duties (registered agent and an IRS tax return), which we'll explain in your quote.",
  "الشركة الأمريكية لا تمنح تأشيرة أو إقامة في أمريكا. ولكل شركة LLC التزامات سنوية (الوكيل المسجّل وإقرار ضريبي لدى IRS)، وسنوضحها في عرض السعر.",
  "Syarikat AS tidak memberikan visa atau pemastautin AS. Setiap LLC AS mempunyai kewajipan tahunan (ejen berdaftar dan penyata cukai IRS), yang akan kami terangkan dalam sebut harga anda.",
  "美国公司不会带来美国签证或居留权。每家美国 LLC 都有年度义务（注册代理人和 IRS 报税），我们会在报价中说明。"),
 ("I confirm these details are correct and agree that Wizz uses them to prepare my US company registration.",
  "أؤكد صحة هذه البيانات وأوافق على أن تستخدمها ويز لتجهيز تسجيل شركتي الأمريكية.",
  "Saya mengesahkan butiran ini betul dan bersetuju Wizz menggunakannya untuk menyediakan pendaftaran syarikat AS saya.",
  "我确认以上信息无误，并同意 Wizz 使用这些信息办理我的美国公司注册。"),
 ("Our team will check your company name and reply with your confirmation and next steps, usually within one business day. We've sent a copy to your email.",
  "سيتحقق فريقنا من اسم الشركة ويرد عليك بالتأكيد والخطوات التالية، عادةً خلال يوم عمل واحد. وأرسلنا نسخة إلى بريدك.",
  "Pasukan kami akan menyemak nama syarikat anda dan membalas dengan pengesahan serta langkah seterusnya, biasanya dalam satu hari bekerja. Kami telah menghantar salinan ke e-mel anda.",
  "我们的团队会核查您的公司名称，通常在一个工作日内回复确认及后续步骤。副本已发送到您的邮箱。"),
 ("US Company Registration Form (LLC) | Wizz Smart Services", "نموذج تسجيل شركة أمريكية (LLC) | ويز للخدمات الذكية", "Borang Pendaftaran Syarikat AS (LLC) | Wizz Smart Services", "美国公司注册表（LLC）| Wizz Smart Services"),
]
# strings shared with the Malaysia form (already translated there): contact, names, owner fields, notes, submit, errors
for en, ar, ms, zh in UTX:
    AR_SRC.setdefault(en, ar)

US_STATES_F = ["New Mexico (recommended, no annual report)", "Wyoming", "Delaware", "Another state, or not sure"]
US_SELL = ["Services (consulting, software, design…)", "E-commerce with my own brand", "E-commerce reselling other brands", "Trading / import and export", "Other / not sure yet"]
US_YN = ["Yes", "No", "Not sure yet"]

def _owner(i):
    p = f"o{i}_"
    return f'''<fieldset class="mf-p" data-p="{i}"{"" if i == 1 else " hidden"}>
  <h3 class="mf-ph">{T("span", "Owner")} <span class="ltr">{i}</span></h3>
  <div class="mf-g">
    <div class="full">{_ml(p+"name", "Full name as in passport")}<input id="{p}name" data-k="name" dir="ltr" maxlength="150" required autocomplete="off"></div>
    <div>{_ml(p+"nat", "Nationality")}<input id="{p}nat" data-k="nat" maxlength="80" required></div>
    <div>{_ml(p+"passport", "Passport number")}<input id="{p}passport" data-k="passport" dir="ltr" maxlength="40" required autocomplete="off" class="mf-up"></div>
    <div>{_ml(p+"dob", "Date of birth")}<input id="{p}dob" data-k="dob" type="date" min="1920-01-01" required></div>
    <div>{_ml(p+"share", "Share (%)")}<input id="{p}share" data-k="share" type="number" min="1" max="100" step="any" inputmode="decimal" required{' value="100"' if i == 1 else ""}></div>
    <div>{_ml(p+"nid", "National ID number (optional)")}<input id="{p}nid" data-k="nid" dir="ltr" maxlength="40" autocomplete="off"></div>
    <div class="full">{_ml(p+"address", "Full residential address")}<input id="{p}address" data-k="address" maxlength="400" required></div>
  </div>
</fieldset>'''

uf_form = f'''<form id="ufForm" class="mf-form" novalidate>
  <p hidden><label>Leave this empty <input name="company_website" tabindex="-1" autocomplete="off"></label></p>
  <fieldset class="mf-sec">{_leg(1, "Your contact details")}
    <div class="mf-g">
      <div>{_ml("uf_name", "Full name")}<input id="uf_name" autocomplete="name" maxlength="120" required></div>
      <div>{_ml("uf_email", "Email")}<input id="uf_email" type="email" dir="ltr" autocomplete="email" maxlength="200" required></div>
      <div>{_ml("uf_phone", "WhatsApp / phone")}<input id="uf_phone" type="tel" dir="ltr" autocomplete="tel" maxlength="60" required></div>
      <div>{_ml("uf_country", "Country of residence")}<input id="uf_country" autocomplete="country-name" maxlength="80" required></div>
    </div>
  </fieldset>
  <fieldset class="mf-sec">{_leg(2, "US state")}
    <div class="mf-g"><div class="full">{_ml("uf_state", "Which state?")}<select id="uf_state" required>{_opts(US_STATES_F)}</select></div></div>
    {T("p", "New Mexico has the lowest yearly cost and no annual report. Wyoming and Delaware cost more each year; we'll confirm the price in your quote.", "mf-hint")}
  </fieldset>
  <fieldset class="mf-sec">{_leg(3, "Company name")}
    {T("p", "Give us 3 names in order of preference. We use the first one that's available in your state. Every name ends with LLC.", "mf-hint")}
    <div class="mf-names">
      {"".join(f'<div>{_ml(f"uf_n{i}", lab)}<div class="mf-name"><input id="uf_n{i}" class="mf-up" dir="ltr" maxlength="100" autocomplete="off"{" required" if i == 1 else ""}><span class="mf-suf ltr">LLC</span></div></div>' for i, lab in ((1, "First choice"), (2, "Second choice"), (3, "Third choice")))}
    </div>
  </fieldset>
  <fieldset class="mf-sec">{_leg(4, "Your business")}
    <div class="mf-g">
      <div class="full">{_ml("uf_bus", "What will the company do?")}<textarea id="uf_bus" maxlength="1000" rows="3" required></textarea></div>
      <div>{_ml("uf_sell", "How will you sell?")}<select id="uf_sell" required>{CHOOSE}{_opts(US_SELL)}</select></div>
      <div>{_ml("uf_web", "Website or social media page (optional)")}<input id="uf_web" dir="ltr" maxlength="200"></div>
      <div class="full">{_ml("uf_bank", "Do you need a business bank or payment account?")}<select id="uf_bank" required>{CHOOSE}{_opts(US_YN)}</select></div>
    </div>
    {T("p", "Bank and payment accounts (Wise, Payoneer, Airwallex, Stripe and others) are approved by each provider under its own rules and country list. We help with the application but can't guarantee approval.", "mf-hint")}
  </fieldset>
  <fieldset class="mf-sec">{_leg(5, "Owners (members)")}
    <div class="mf-g">
      <div>{_ml("uf_count", "Number of owners")}<select id="uf_count">{"".join(f'<option value="{i}">{i}</option>' for i in range(1, 7))}</select></div>
      <div class="mf-cnote">{T("p", "Fill in each person's details exactly as in their passport.", "mf-hint")}{T("p", "More than 6 owners? Tell us in the notes.", "mf-hint")}</div>
    </div>
    {"".join(_owner(i) for i in range(1, 7))}
    {T("p", "The shares should add up to 100%.", "err mf-sharerr")}
    <div class="mf-notes">
      {T("p", "Owner 1 is the responsible person on the EIN application with the IRS.")}
      {T("p", "A US company doesn't give a US visa or residency. Every US LLC has yearly duties (registered agent and an IRS tax return), which we'll explain in your quote.")}
    </div>
  </fieldset>
  <fieldset class="mf-sec">{_leg(6, "Anything else")}
    <div class="mf-g">
      <div class="full">{_ml("uf_notes", "Notes (optional)")}<textarea id="uf_notes" maxlength="3000" rows="3"></textarea></div>
      <div>{_ml("uf_ref", "Referral code (optional)")}<input id="uf_ref" class="ref-in" dir="ltr" maxlength="16" autocomplete="off"></div>
    </div>
    <label class="rf-agree mf-agree"><input type="checkbox" id="uf_ok"> <span{tk("I confirm these details are correct and agree that Wizz uses them to prepare my US company registration.")}>I confirm these details are correct and agree that Wizz uses them to prepare my US company registration.</span></label>
  </fieldset>
  <div class="formfoot mf-foot"><button class="btn solid" type="submit"><span class="dot"></span>{T("span", "Send my details")}</button>{T("small", "Your passport details go only to our team and are used only for your registration.")}</div>
  {T("p", "Please fill in the highlighted fields.", "err mf-e1")}
  {T("p", "Sorry, something went wrong. Please try again, or message us on WhatsApp.", "err mf-e2")}
</form>
<div class="out mf-out" id="ufOut" hidden role="status" tabindex="-1">
  <span class="out-ic">{CHECK}</span>
  {T("h2", "We've received your details", "out-t")}
  {T("p", "Our team will check your company name and reply with your confirmation and next steps, usually within one business day. We've sent a copy to your email.", "out-p")}
  <p class="out-ref" id="ufRefW" hidden>{T("span", "Reference")}: <bdi id="ufRef"></bdi></p>
  <div class="out-act"><a class="btn wa" id="ufWa" target="_blank" rel="noopener">{T("span", "Chat on WhatsApp")}</a></div>
</div>'''

UF_JS = r"""<script>
(function(){
  const $=id=>document.getElementById(id), f=$('ufForm');
  const L=()=>document.documentElement.lang||'en';
  const emailOk=v=>/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
  try{const r=JSON.parse(localStorage.getItem('wizz-ref')||'null');if(r&&r.c&&!$('uf_ref').value)$('uf_ref').value=r.c;}catch(_){}
  // ?state=wy|de|nm preselects the state
  const st={nm:0,wy:1,de:2}[(new URLSearchParams(location.search).get('state')||'').toLowerCase()];if(st!=null)$('uf_state').selectedIndex=st;
  f.querySelectorAll('.mf-up').forEach(i=>i.addEventListener('input',()=>{const p=i.selectionStart;i.value=i.value.toUpperCase();try{i.setSelectionRange(p,p)}catch(_){}}));
  const clean=n=>n.toUpperCase().replace(/[,\s]*\b(L\.?L\.?C\.?|LIMITED LIABILITY COMPANY)\s*$/i,'').trim();
  const cards=[...f.querySelectorAll('.mf-p')];
  function setCount(){const n=+$('uf_count').value;cards.forEach((c,i)=>{c.hidden=i>=n;c.querySelectorAll('input,select').forEach(x=>x.disabled=i>=n);});if(n===1)$('o1_share').value=100;}
  $('uf_count').addEventListener('change',setCount);setCount();
  const e1=f.querySelector('.mf-e1'),e2=f.querySelector('.mf-e2'),eS=f.querySelector('.mf-sharerr');
  f.addEventListener('input',e=>{if(e.target.classList)e.target.classList.remove('bad');});
  f.addEventListener('change',e=>{if(e.target.classList)e.target.classList.remove('bad');});
  f.addEventListener('submit',async e=>{
    e.preventDefault();[e1,e2,eS].forEach(x=>x.hidden=true);
    const bad=[];
    f.querySelectorAll('[required]').forEach(x=>{if(x.disabled)return;const v=x.value.trim();if(!v||(x.type==='email'&&!emailOk(v)))bad.push(x);});
    const ok=$('uf_ok');if(!ok.checked)bad.push(ok.parentNode);
    f.querySelectorAll('.bad').forEach(x=>x.classList.remove('bad'));bad.forEach(x=>x.classList.add('bad'));
    if(bad.length){e1.hidden=false;bad[0].scrollIntoView({behavior:'smooth',block:'center'});if(bad[0].focus)bad[0].focus({preventScroll:true});return;}
    const n=+$('uf_count').value, ps=cards.slice(0,n).map(c=>{const o={};c.querySelectorAll('[data-k]').forEach(x=>o[x.dataset.k]=x.value.trim());return o;});
    const tot=ps.reduce((t,p)=>t+(parseFloat(p.share)||0),0);
    if(Math.abs(tot-100)>0.01){eS.hidden=false;cards.slice(0,n).forEach(c=>c.querySelector('[data-k=share]').classList.add('bad'));eS.scrollIntoView({behavior:'smooth',block:'center'});return;}
    const opt=s=>s.options[s.selectedIndex].value;
    const d={name:$('uf_name').value,email:$('uf_email').value,phone:$('uf_phone').value,country:$('uf_country').value,
      state:opt($('uf_state')),names:[1,2,3].map(i=>clean($('uf_n'+i).value)).filter(Boolean),business:$('uf_bus').value,
      sell:opt($('uf_sell')),website:$('uf_web').value,bank:opt($('uf_bank')),owners:ps,notes:$('uf_notes').value,
      ref:$('uf_ref').value,lang:L(),company_website:f.company_website.value};
    const b=f.querySelector('button[type=submit]');b.disabled=true;
    try{
      const r=await fetch('/.netlify/functions/us-form',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)});
      const j=await r.json().catch(()=>({}));if(!r.ok||!j.ok)throw 0;
      f.hidden=true;const o=$('ufOut');
      if(j.ref){$('ufRef').textContent=j.ref;$('ufRefW').hidden=false;}
      $('ufWa').href='https://wa.me/601124477685?text='+encodeURIComponent((L()==='ar'?'مرحباً ويز، أرسلت نموذج تسجيل شركتي الأمريكية. ':L()==='ms'?'Hai Wizz, saya telah menghantar borang syarikat AS saya. ':"Hi Wizz, I've sent my US company form. ")+(j.ref?'Ref: '+j.ref:d.names[0]+' LLC'));
      o.hidden=false;o.scrollIntoView({behavior:'smooth',block:'start'});o.focus({preventScroll:true});
      if(window.gtag)gtag('event','generate_lead',{form:'us_company'});
    }catch(_){e2.hidden=false;}finally{b.disabled=false;}
  });
})();
</script>"""

uf_steps = "".join(f'<li>{T("span", s)}</li>' for s in ("We check your company name with the state", "You confirm and pay your package", "We file your LLC and apply for the EIN"))
uf_body = hero_t("US company registration", "Register your US company",
    "Fill in this form with your company and owner details. We check your company name with the state and send you a confirmation. It takes about 10 minutes.") + f'''
<section class="block">
  <div class="wrap mf-wrap">
    <div class="mf-next">{T("p", "What happens next", "eyebrow")}<ol class="out-steps mf-steps">{uf_steps}</ol></div>
    {uf_form}
  </div>
</section>
<p class="us-disc wrap"><span{tk(DISC)}>{esc(DISC)}</span></p>'''
for _c in ("err mf-sharerr", "err mf-e1", "err mf-e2"):
    uf_body = uf_body.replace(f'class="{_c}"', f'class="{_c}" hidden')
page("us-company-form.html", "US Company Registration Form (LLC) | Wizz Smart Services",
     "Send us your details for a US LLC: state, three proposed names, your business and the owners. We check the name with the state and confirm your next steps.",
     uf_body, scripts=ar_script() + UF_JS)
