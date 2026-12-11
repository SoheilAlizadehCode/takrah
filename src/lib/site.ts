// ─── تنظیمات کلی سایت تک‌راه ───
// برای اتصال گوگل ادسنس، فقط کافیست شناسه ناشر خود را در adsenseClientId قرار دهید
export const siteConfig = {
  name: "تک‌راه",
  latinName: "TakRah",
  tagline: "مسیر تو به دنیای هوش مصنوعی",
  description:
    "تک‌راه مرجع فارسی‌زبان هوش مصنوعی است؛ آموزش‌های ساده و کاربردی، اخبار و ترندهای دنیای AI و راه‌های واقعی کسب درآمد از هوش مصنوعی برای کاربران ایرانی.",
  // دامنه رسمی سایت — دامنه اختصاصی خریداری‌شده (۱۴۰۵).
  // اگر خواستید دوباره عوضش کنید، یا متغیر محیطی
  // NEXT_PUBLIC_SITE_URL در Vercel را تنظیم کنید (اولویت دارد) یا همین پیش‌فرض را تغییر دهید.
  url:
    process.env.NEXT_PUBLIC_SITE_URL?.replace(/\/$/, "") ??
    "https://takrah.top",
  // آدرس کانال تلگرام (مثال: "https://t.me/takrah_ai")
  // وقتی مقدار خالی باشد، لینک تلگرام در سایت نمایش داده نمی‌شود.
  telegramChannel: "https://t.me/takrahTop",
  // ربات تلگرام تک‌راه — جستجوی مقاله‌ها داخل تلگرام (ربات دوم بعد از محدودیت ربات اول)
  telegramBot: "https://t.me/TakrahTop_support_bot",
  // شناسه ناشر گوگل ادسنس — مثال: ca-pub-1234567890123456
  // بعد از تایید ادسنس این مقدار را پر کنید تا اسکریپت تبلیغات فعال شود
  adsenseClientId: "",
  // شناسه گوگل آنالیتیکس ۴ (Measurement ID)
  // برای تغییر در آینده فقط همین مقدار را عوض کنید؛ اگر متغیر محیطی
  // NEXT_PUBLIC_GA_ID در Vercel تنظیم شود، بر این مقدار اولویت دارد.
  gaMeasurementId:
    process.env.NEXT_PUBLIC_GA_ID ?? "G-D24JYMP9ME",
  email: "info@takrah.top",
  founded: "۱۴۰۵",
};

// ─── نویسندهٔ سایت (E-E-A-T برای گوگل و Discover) ───
// همهٔ مقاله‌ها با نام این شخص منتشر می‌شوند؛ صفحهٔ /author معرفی کامل اوست.
export const siteAuthor = {
  name: "طیب علیزاده",
  latinName: "Tayeb Alizadeh",
  role: "بنیان‌گذار و سردبیر تک‌راه",
  slug: "/author",
  bioShort:
    "متخصص هوش مصنوعی و برنامه‌نویسی و بنیان‌گذار تک‌راه؛ مسیر یادگیری AI و درآمد واقعی از آن را ساده‌ترین زبان ممکن آموزش می‌دهد.",
  telegram: "https://t.me/takrahTop",
};

export type PageId = "about" | "contact" | "privacy" | "terms";

/** ساخت آدرس‌های واقعی سایت (به‌جای مسیرهای هش‌دار قبلی) */
export const hrefs = {
  home: "/",
  category: (id: string) => `/category/${id}`,
  article: (slug: string) => `/article/${slug}`,
  page: (id: PageId) => `/${id}`,
  // بخش ویژه دانش‌آموزان: کتابخانه کتاب‌های درسی
  studentHome: "/student",
  studentBook: (slug: string) => `/student/${slug}`,
  // دایرهٔ ابزارهای هوش مصنوعی — خندق استراتژیک طرح ۹۰روزه
  toolsHome: "/tools",
  aiTool: (slug: string) => `/tools/${slug}`,
};

export interface Category {
  id: string;
  name: string;
  description: string;
}

export const categories: Category[] = [
  {
    id: "ai",
    name: "هوش مصنوعی",
    description:
      "راهنمای دنیای هوش مصنوعی به زبان ساده؛ از مفاهیم پایه تا ترفندهای استفاده از ابزارهای هوشمند در کار و زندگی روزمره.",
  },
  {
    id: "mobile",
    name: "موبایل",
    description:
      "راهنمای خرید گوشی، ترفندهای کاربردی، مقایسه‌ها و هر آنچه برای استفاده هوشمندانه‌تر از گوشی همراه لازم دارید.",
  },
  {
    id: "security",
    name: "امنیت و حریم خصوصی",
    description:
      "محافظت از حساب‌ها، رمزهای عبور قوی، شناخت کلاهبرداری‌های اینترنتی و نکات حفظ حریم خصوصی در فضای دیجیتال.",
  },
  {
    id: "software",
    name: "آموزش نرم‌افزار",
    description:
      "آموزش گام‌به‌گام نرم‌افزارهای کاربردی مانند اکسل، ورد و ابزارهای اداری برای افزایش بهره‌وری در کار و تحصیل.",
  },
  {
    id: "web-tools",
    name: "اینترنت و ابزارها",
    description:
      "معرفی بهترین ابزارهای آنلاین، سرویس‌های وب و ترفندهای اینترنتی که کارهای روزانه شما را ساده‌تر می‌کنند.",
  },
  {
    id: "programming",
    name: "برنامه‌نویسی",
    description:
      "نقشه راه یادگیری برنامه‌نویسی از صفر، معرفی زبان‌ها و منابع آموزشی رایگان برای شروع مسیر شغلی در دنیای تکنولوژی.",
  },
  {
    id: "student",
    name: "دانش‌آموز",
    description:
      "کتابخانه دانش‌آموزی تک‌راه؛ پودمان‌های کتاب‌های درسی رشته شبکه و نرم‌افزار رایانه (پایه دوازدهم) به‌صورت مقاله‌های ساده، جذاب و امتحان‌پس‌ده بازنویسی شده‌اند؛ همراه با نکات کارگاهی و ارزشیابی.",
  },
];

export const getCategory = (id: string): Category =>
  categories.find((c) => c.id === id) ?? categories[0];

// ─── صفحات ثابت ───
export const staticPages: { id: PageId; title: string }[] = [
  { id: "about", title: "درباره تک‌راه" },
  { id: "contact", title: "تماس با ما" },
  { id: "privacy", title: "سیاست حفظ حریم خصوصی" },
  { id: "terms", title: "قوانین و مقررات" },
];
