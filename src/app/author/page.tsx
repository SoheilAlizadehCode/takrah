import type { Metadata } from "next";
import Link from "next/link";
import { ArrowLeft, BookOpen, Mail, PenLine, Send, ShieldCheck, Sparkles } from "lucide-react";
import { articles } from "@/data";
import { categories, siteAuthor, siteConfig } from "@/lib/site";
import { toFaDigits } from "@/lib/format";

export const metadata: Metadata = {
  title: "طیب علیزاده — بنیان‌گذار و سردبیر تک‌راه",
  description:
    "معرفی طیب علیزاده، بنیان‌گذار و نویسندهٔ تک‌راه؛ مرجع فارسی آموزش هوش مصنوعی و راه‌های واقعی درآمد از آن.",
  alternates: { canonical: "/author" },
  openGraph: {
    type: "profile",
    title: "طیب علیزاده — بنیان‌گذار و سردبیر تک‌راه",
    description:
      "معرفی نویسندهٔ تک‌راه؛ مرجع فارسی آموزش هوش مصنوعی و راه‌های واقعی درآمد از آن.",
    url: "/author",
    siteName: siteConfig.name,
    locale: "fa_IR",
  },
};

const personJsonLd = {
  "@context": "https://schema.org",
  "@type": "Person",
  name: siteAuthor.name,
  alternateName: siteAuthor.latinName,
  url: `${siteConfig.url}${siteAuthor.slug}`,
  jobTitle: siteAuthor.role,
  description: siteAuthor.bioShort,
  worksFor: {
    "@type": "Organization",
    name: siteConfig.name,
    url: siteConfig.url,
  },
  sameAs: [siteAuthor.telegram, siteConfig.url],
};

const principles = [
  {
    icon: PenLine,
    title: "به زبان ساده، بدون تعارف",
    text: "هر مفهوم تکنیکال در تک‌راه باید با زبانی نوشته شود که یک دانش‌آموز یا کارمند غیرفنی بفهمد؛ اگر تخصصی است، همان‌جا توضیح داده می‌شود.",
  },
  {
    icon: ShieldCheck,
    title: "مسئولیت صحت محتوا",
    text: "تمام مقاله‌های تک‌راه قبل از انتشار بازخوانی می‌شوند؛ ابزارها و قیمت‌ها واقعاً تست یا راستی‌آزمایی می‌شوند و اگر مقاله‌ای قدیمی شود، به‌روزرسانی می‌شود.",
  },
  {
    icon: Sparkles,
    title: "تبلیغ جدا از محتواست",
    text: "محل تبلیغات همیشه از متن تحریریه تفکیک شده است؛ هیچ ابزاری به‌خاطر تبلیغ، توصیه نمی‌شود.",
  },
];

export default function AuthorPage() {
  const articleCount = articles.length;

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(personJsonLd) }}
      />
      <div className="mx-auto max-w-4xl px-4 py-10 sm:px-6 sm:py-14">
        {/* سربرگ نویسنده */}
        <header className="flex flex-col items-center gap-5 rounded-2xl border border-border/70 bg-card p-8 text-center">
          <span
            className="flex h-20 w-20 items-center justify-center rounded-full bg-gradient-to-br from-primary/25 to-primary/5 text-4xl font-extrabold text-primary"
            aria-hidden="true"
          >
            {siteAuthor.name.charAt(0)}
          </span>
          <div>
            <h1 className="text-2xl font-extrabold sm:text-3xl">{siteAuthor.name}</h1>
            <p className="mt-2 text-sm font-bold text-primary">{siteAuthor.role}</p>
            <p className="mt-1 text-xs text-muted-foreground">{siteAuthor.latinName}</p>
          </div>
          <p className="max-w-xl text-[0.95rem] leading-8 text-muted-foreground">
            {siteAuthor.bioShort}
          </p>
        </header>

        {/* آمار */}
        <div className="mt-6 grid grid-cols-3 gap-3 text-center">
          <div className="rounded-xl border border-border/70 bg-muted/30 p-4">
            <p className="text-xl font-extrabold text-primary sm:text-2xl">
              {toFaDigits(articleCount)}
            </p>
            <p className="mt-1 text-xs text-muted-foreground">مقالهٔ منتشرشده</p>
          </div>
          <div className="rounded-xl border border-border/70 bg-muted/30 p-4">
            <p className="text-xl font-extrabold text-primary sm:text-2xl">
              {toFaDigits(categories.length)}
            </p>
            <p className="mt-1 text-xs text-muted-foreground">دسته‌بندی محتوایی</p>
          </div>
          <div className="rounded-xl border border-border/70 bg-muted/30 p-4">
            <p className="text-xl font-extrabold text-primary sm:text-2xl">{siteConfig.founded}</p>
            <p className="mt-1 text-xs text-muted-foreground">سال شروع تک‌راه</p>
          </div>
        </div>

        {/* داستان */}
        <section className="mt-10 space-y-4 text-[1.02rem] leading-[2.2] text-foreground/90">
          <h2 className="flex items-center gap-3 text-xl font-extrabold">
            <span className="h-6 w-1.5 rounded-full bg-primary" aria-hidden="true" />
            چرا تک‌راه؟
          </h2>
          <p>
            من طیب هستم؛ بنیان‌گذار تک‌راه. شروع این کار از یک سؤال ساده بود: چرا تقریباً همهٔ
            آموزش‌های خوب هوش مصنوعی یا انگلیسی‌اند یا این‌قدر تخصصی‌اند که آدم عادی از همان
            پاراگراف اول جا می‌ماند؟ درحالی‌که هوش مصنوعی دیگر لوکس نیست؛ ابزار کار، درس و
            کسب‌وکار روزمره است و فارسی‌زبان‌ها هم حق دارند ساده و دقیق یادش بگیرند.
          </p>
          <p>
            تک‌راه در سال ۱۴۰۵ با همین هدف ساخته شد: مرجعی فارسی که آموزش هوش مصنوعی را از صفر
            شروع می‌کند و مسیر را تا درآمد واقعی ادامه می‌دهد — از راهنمای ابزارها و مقایسه‌ها
            گرفته تا روش‌های کسب درآمد و پروژه‌های عملی. بخش دانش‌آموزی سایت هم برای دانش‌آموزان
            رشتهٔ شبکه و نرم‌افزار رایانه ساخته شده تا کتاب‌های درسی‌شان را به زبان امتحان‌پس‌ده
            بازخوانی کنند.
          </p>
          <p>
            من همهٔ مقاله‌ها را خودم می‌نویسم یا بازبینی می‌کنم و پاسخ‌گوی صحتشان هستم. اگر جایی
            مطمئن نیستم، همان را شفاف می‌نویسم؛ اگر ابزاری هنوز کامل نیست، همان را می‌گویم.
            اعتماد شما مهم‌تر از کلیک است.
          </p>
        </section>

        {/* اصول تحریریه */}
        <section className="mt-10" aria-labelledby="principles-heading">
          <h2 id="principles-heading" className="mb-5 flex items-center gap-3 text-xl font-extrabold">
            <span className="h-6 w-1.5 rounded-full bg-primary" aria-hidden="true" />
            اصول تحریریه
          </h2>
          <div className="grid gap-4 sm:grid-cols-3">
            {principles.map((p) => (
              <div key={p.title} className="rounded-xl border border-border/70 bg-card p-5">
                <span className="flex h-10 w-10 items-center justify-center rounded-lg bg-primary/10 text-primary">
                  <p.icon className="h-5 w-5" aria-hidden="true" />
                </span>
                <h3 className="mt-3 text-sm font-extrabold">{p.title}</h3>
                <p className="mt-2 text-xs leading-7 text-muted-foreground">{p.text}</p>
              </div>
            ))}
          </div>
        </section>

        {/* ارتباط */}
        <section className="mt-10 rounded-xl border border-border/70 bg-muted/30 p-6">
          <h2 className="text-lg font-extrabold">با من در ارتباط باش</h2>
          <p className="mt-2 text-sm leading-7 text-muted-foreground">
            پیشنهاد موضوع، اصلاح محتوا یا همکاری — از هرکدام از مسیرهای زیر می‌توانی مستقیم به من
            برسانی؛ معمولاً در کمتر از ۲۴ ساعت جواب می‌دهم.
          </p>
          <div className="mt-4 flex flex-wrap gap-2">
            <Link
              href={siteAuthor.telegram}
              className="inline-flex items-center gap-1.5 rounded-lg bg-primary px-4 py-2 text-sm font-bold text-primary-foreground transition-opacity hover:opacity-90"
            >
              <Send className="h-4 w-4" aria-hidden="true" />
              کانال تلگرام تک‌راه
            </Link>
            <a
              href={`mailto:${siteConfig.email}`}
              className="inline-flex items-center gap-1.5 rounded-lg border border-border bg-background px-4 py-2 text-sm font-bold transition-colors hover:bg-muted"
            >
              <Mail className="h-4 w-4" aria-hidden="true" />
              {siteConfig.email}
            </a>
            <Link
              href="/about"
              className="inline-flex items-center gap-1.5 rounded-lg border border-border bg-background px-4 py-2 text-sm font-bold transition-colors hover:bg-muted"
            >
              <BookOpen className="h-4 w-4" aria-hidden="true" />
              دربارهٔ تک‌راه
            </Link>
          </div>
        </section>

        {/* بازگشت به مقاله‌ها */}
        <div className="mt-8 text-center">
          <Link
            href="/"
            className="inline-flex items-center gap-1.5 text-sm font-bold text-primary transition-colors hover:text-primary/80"
          >
            دیدن مقاله‌های تک‌راه
            <ArrowLeft className="h-4 w-4" aria-hidden="true" />
          </Link>
        </div>
      </div>
    </>
  );
}
