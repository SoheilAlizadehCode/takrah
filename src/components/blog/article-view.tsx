import Image from "next/image";
import { TrackedLink } from "@/components/blog/tracked-link";
import Link from "next/link";
import { Clock, User, Lightbulb, ChevronLeft, Home, ListTree, Bot, Send, BookOpen } from "lucide-react";
import type { Article } from "@/lib/blog-types";
import { getCategory, hrefs, siteAuthor, siteConfig } from "@/lib/site";
import { getStudentBook } from "@/lib/student";
import { getRelated } from "@/data";
import { toFaDigits } from "@/lib/format";
import { CategoryIcon } from "./category-icon";
import { AffiliateBox } from "./affiliate-box";
import { ProductAffiliateBox } from "./product-affiliate-box";
import { ChannelJoinBox } from "./channel-join-box";
import { AFFILIATE_BOX_SLUGS } from "@/data/affiliates";
import { PackageCtaBox } from "./package-cta-box";
import { AuthorBox } from "./author-box";
import { PACKAGE_CTA_SLUGS } from "@/data/package-cta";
import { ArticleCard } from "./cards";
import { ReadingProgress } from "./reading-progress";

// ─── نمایش یک بلوک محتوایی ───
/** لینک‌های درون‌متنی به شکل [متن](مسیر) را به لینک واقعی تبدیل می‌کند */
function withInlineLinks(text: string) {
  return text.split(/(\[[^\]]+\]\([^)]+\))/g).map((part, i) => {
    const m = part.match(/^\[([^\]]+)\]\(([^)]+)\)$/);
    if (!m) return part;
    return (
      <Link
        key={i}
        href={m[2]}
        className="font-medium text-primary underline decoration-primary/40 underline-offset-4 transition-colors hover:text-primary/80"
      >
        {m[1]}
      </Link>
    );
  });
}

function BlockView({ block, id }: { block: Article["blocks"][number]; id?: string }) {
  switch (block.type) {
    case "p":
      return (
        <p className="text-[1.05rem] leading-[2.2] text-foreground/90">{withInlineLinks(block.text)}</p>
      );
    case "h2":
      return (
        <h2
          id={id}
          className="mt-12 flex scroll-mt-24 items-center gap-3 text-[1.4rem] font-extrabold leading-[1.8] first:mt-0"
        >
          <span className="h-7 w-1.5 shrink-0 rounded-full bg-primary" aria-hidden="true" />
          {block.text}
        </h2>
      );
    case "h3":
      return (
        <h3 className="mt-8 text-xl font-bold leading-[1.8]">{block.text}</h3>
      );
    case "list":
      return block.ordered ? (
        <ol className="my-4 space-y-4">
          {block.items.map((item, i) => (
            <li key={i} className="flex gap-3 text-[1.02rem] leading-[2.1] text-foreground/90">
              <span className="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-primary/10 text-sm font-bold text-primary">
                {toFaDigits(i + 1)}
              </span>
              <span>{withInlineLinks(item)}</span>
            </li>
          ))}
        </ol>
      ) : (
        <ul className="my-4 space-y-3">
          {block.items.map((item, i) => (
            <li key={i} className="flex gap-3 text-[1.02rem] leading-[2.1] text-foreground/90">
              <span className="mt-[0.85rem] h-2 w-2 shrink-0 rounded-full bg-primary/70" aria-hidden="true" />
              <span>{withInlineLinks(item)}</span>
            </li>
          ))}
        </ul>
      );
    case "quote":
      return (
        <blockquote className="my-6 rounded-e-xl border-s-4 border-primary/70 bg-muted/50 p-5">
          <p className="text-[1.02rem] font-medium leading-[2.1] text-foreground/90">
            {block.text}
          </p>
        </blockquote>
      );
    case "tip":
      return (
        <aside className="my-6 rounded-xl border border-primary/25 bg-primary/[0.06] p-5">
          <p className="mb-2 flex items-center gap-2 text-sm font-bold text-primary">
            <Lightbulb className="h-4 w-4" aria-hidden="true" />
            {block.title ?? "نکته"}
          </p>
          <p className="text-[0.98rem] leading-[2.1] text-foreground/85">{block.text}</p>
        </aside>
      );
    case "table":
      return (
        <div className="my-6 overflow-x-auto rounded-xl border border-border/70">
          <table className="w-full min-w-[480px] border-collapse text-sm">
            <thead>
              <tr className="bg-muted/70">
                {block.headers.map((h, i) => (
                  <th key={i} className="border-b border-border/70 px-4 py-3 text-start font-bold">
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {block.rows.map((row, i) => (
                <tr key={i} className="odd:bg-background even:bg-muted/30">
                  {row.map((cell, j) => (
                    <td key={j} className="border-b border-border/40 px-4 py-3 leading-7">
                      {cell}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      );
    default:
      return null;
  }
}

// ─── فهرست مطالب (لینک‌های بومی مرورگر — بدون جاوااسکریپت) ───
function TableOfContents({ headings }: { headings: { id: string; text: string }[] }) {
  if (headings.length === 0) return null;
  return (
    <nav aria-label="فهرست مطالب" className="rounded-xl border border-border/70 bg-card p-5">
      <p className="mb-3 flex items-center gap-2 text-sm font-bold">
        <ListTree className="h-4 w-4 text-primary" aria-hidden="true" />
        فهرست مطالب
      </p>
      <ol className="space-y-2.5">
        {headings.map((h, i) => (
          <li key={h.id}>
            <a
              href={`#${h.id}`}
              className="flex gap-2 text-sm leading-6 text-muted-foreground transition-colors hover:text-primary"
            >
              <span className="font-bold text-primary/60">{toFaDigits(i + 1)}.</span>
              {h.text}
            </a>
          </li>
        ))}
      </ol>
    </nav>
  );
}

// ─── نمای کامل مقاله ───
export function ArticleView({ article }: { article: Article }) {
  const category = getCategory(article.category);
  const book = article.book ? getStudentBook(article.book) : undefined;
  const firstPIndex = article.blocks.findIndex((b) => b.type === "p");
  const midIndex = Math.floor(article.blocks.length / 2);
  const headings = article.blocks
    .map((b, i) => (b.type === "h2" ? { id: `sec-${i}`, text: b.text } : null))
    .filter((x): x is { id: string; text: string } => x !== null);
  const related = getRelated(article);

  return (
    <>
      <ReadingProgress />

      <article className="mx-auto max-w-6xl px-4 py-8 sm:px-6 sm:py-12">
        {/* مسیر راهنما (Breadcrumb) */}
        <nav aria-label="مسیر صفحه" className="mb-6">
          <ol className="flex flex-wrap items-center gap-1.5 text-xs text-muted-foreground sm:text-sm">
            <li>
              <Link
                href="/"
                className="flex items-center gap-1 transition-colors hover:text-primary"
              >
                <Home className="h-3.5 w-3.5" aria-hidden="true" />
                خانه
              </Link>
            </li>
            <li aria-hidden="true">
              <ChevronLeft className="h-3.5 w-3.5" />
            </li>
            <li>
              <Link
                href={hrefs.category(category.id)}
                className="transition-colors hover:text-primary"
              >
                {category.name}
              </Link>
            </li>
            <li aria-hidden="true">
              <ChevronLeft className="h-3.5 w-3.5" />
            </li>
            <li className="line-clamp-1 max-w-[240px] text-foreground/80 sm:max-w-none">
              {article.title}
            </li>
          </ol>
        </nav>

        <div className="grid gap-10 lg:grid-cols-[1fr_260px]">
          {/* ستون اصلی مقاله */}
          <div className="min-w-0">
            {/* سربرگ مقاله */}
            <header className="space-y-5">
              <Link
                href={hrefs.category(category.id)}
                className="flex w-fit items-center gap-1.5 rounded-full bg-primary/10 px-3.5 py-1.5 text-xs font-bold text-primary transition-colors hover:bg-primary/15"
              >
                <CategoryIcon id={category.id} className="h-3.5 w-3.5" />
                {category.name}
              </Link>
              <h1 className="text-2xl font-extrabold leading-[1.7] sm:text-3xl sm:leading-[1.75]">
                {article.title}
              </h1>
              <div className="flex flex-wrap items-center gap-x-4 gap-y-2 text-xs text-muted-foreground sm:text-sm">
                <Link
                  href={siteAuthor.slug}
                  className="flex items-center gap-1.5 transition-colors hover:text-primary"
                >
                  <User className="h-4 w-4" aria-hidden="true" />
                  {siteAuthor.name}
                </Link>
                <span aria-hidden="true">·</span>
                <span>{article.date}</span>
                <span aria-hidden="true">·</span>
                <span className="flex items-center gap-1.5">
                  <Clock className="h-4 w-4" aria-hidden="true" />
                  {toFaDigits(article.readMinutes)} دقیقه مطالعه
                </span>
              </div>
            </header>

            {/* کاور */}
            <figure className="mt-7">
              <div className="relative aspect-[16/9] overflow-hidden rounded-2xl border border-border/60">
                <Image
                  src={article.cover}
                  alt={article.title}
                  fill
                  priority
                  sizes="(max-width: 1024px) 100vw, 760px"
                  className="object-cover"
                />
              </div>
            </figure>

            {/* باکس کتاب درسی مرتبط (مقاله‌های بخش دانش‌آموز) */}
            {book && (
              <div className="mt-6 flex flex-col items-start gap-3 rounded-xl border border-primary/25 bg-primary/[0.06] p-5 sm:flex-row sm:items-center sm:justify-between">
                <div className="flex items-start gap-3">
                  <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-primary/10 text-primary">
                    <BookOpen className="h-5 w-5" aria-hidden="true" />
                  </span>
                  <div>
                    <p className="text-sm font-bold text-foreground">
                      این مقاله بخشی از کتابخانه دانش‌آموزی تک‌راه است
                    </p>
                    <p className="mt-0.5 text-xs leading-6 text-muted-foreground">
                      کتاب درسی «{book.title}» — {book.grade}، {book.field}
                    </p>
                  </div>
                </div>
                <Link
                  href={hrefs.studentBook(book.slug)}
                  className="inline-flex shrink-0 items-center gap-1.5 rounded-lg bg-primary px-4 py-2 text-sm font-bold text-primary-foreground transition-opacity hover:opacity-90"
                >
                  <BookOpen className="h-4 w-4" aria-hidden="true" />
                  همه مقاله‌های این کتاب
                </Link>
              </div>
            )}

            {/* بدنه مقاله */}
            <div className="mt-8 space-y-6">
              {article.blocks.map((block, i) => (
                <div key={i}>
                  <BlockView block={block} id={block.type === "h2" ? `sec-${i}` : undefined} />
                  {/* تبلیغ بعد از پاراگراف اول و وسط مقاله */}
                  {i === firstPIndex && (
                    <>
                      {/* نوار عضویت کانال — بعد از پاراگراف اول همهٔ مقاله‌ها */}
                      <ChannelJoinBox variant="inline" articleSlug={article.slug} />
                      {/* یکتانت میان‌مطلب تصویری تکرارشونده (جانمایی ۱۳۷۹۴۷) */}
                      <div id="pos-article-display-card-123947" className="my-4" />
                    </>
                  )}
                  {i === midIndex && (
                    <div id="pos-article-display-card-123947" className="my-4" />
                  )}
                </div>
              ))}
            </div>

            {/* باکس CTA پکیج‌های JSDevelop — فقط مقاله‌های هدف (PACKAGE_CTA_SLUGS) */}
            {PACKAGE_CTA_SLUGS.includes(article.slug) && (
              <PackageCtaBox articleSlug={article.slug} />
            )}

            {/* باکس افیلیت صرافی‌ها — فقط مقاله‌های هدف (AFFILIATE_BOX_SLUGS) */}
            {AFFILIATE_BOX_SLUGS.includes(article.slug) && (
              <AffiliateBox articleSlug={article.slug} />
            )}

            {/* باکس محصول‌های افیلیو (دیجی‌کالا/اسنپ‌شاپ) — فقط مقاله‌های دارای محصول */}
            <ProductAffiliateBox articleSlug={article.slug} />

            {/* باکس عضویت کانال تلگرام — انتهای همهٔ مقاله‌ها */}
            <ChannelJoinBox variant="full" articleSlug={article.slug} />

            {/* تبلیغ پایین مقاله — یکتانت میان‌مطلب */}
            <div id="pos-article-display-card-123947" className="my-4" />

            {/* برچسب‌ها */}
            <div className="mt-8 flex flex-wrap items-center gap-2">
              {article.tags.map((tag) => (
                <span
                  key={tag}
                  className="rounded-full border border-border/70 bg-muted/40 px-3 py-1 text-xs text-muted-foreground"
                >
                  #{tag}
                </span>
              ))}
            </div>

            {/* باکس نویسنده — سیگنال E-E-A-T */}
            <AuthorBox />

            {/* دعوت به ربات و کانال تلگرام */}
            {siteConfig.telegramBot ? (
              <div className="mt-8 flex flex-col items-start gap-3 rounded-xl border border-border/70 bg-muted/30 p-5 sm:flex-row sm:items-center sm:justify-between">
                <p className="text-sm leading-7 text-muted-foreground">
                  💬 این مقاله رو با کلمه‌ی کلیدی توی <b className="text-foreground">ربات تلگرام تک‌راه</b> هم می‌تونی پیدا کنی و برای دوستات بفرستی.
                </p>
                <div className="flex shrink-0 gap-2">
                  <TrackedLink
                    href={siteConfig.telegramBot}
                    event="telegram_click"
                    params={{ location: "article", target: "bot" }}
                    className="inline-flex items-center gap-1.5 rounded-lg bg-primary px-4 py-2 text-sm font-bold text-primary-foreground transition-opacity hover:opacity-90"
                  >
                    <Bot className="h-4 w-4" aria-hidden="true" />
                    ربات تک‌راه
                  </TrackedLink>
                  <TrackedLink
                    href={siteConfig.telegramChannel}
                    event="telegram_click"
                    params={{ location: "article", target: "channel" }}
                    className="inline-flex items-center gap-1.5 rounded-lg border border-border bg-background px-4 py-2 text-sm font-bold transition-colors hover:bg-muted"
                  >
                    <Send className="h-4 w-4" aria-hidden="true" />
                    کانال
                  </TrackedLink>
                </div>
              </div>
            ) : null}
          </div>

          {/* ستون کناری: فهرست مطالب */}
          <aside className="hidden lg:block">
            <div className="sticky top-24 space-y-6">
              <TableOfContents headings={headings} />
            </div>
          </aside>
        </div>

        {/* مقالات مرتبط */}
        <section className="mt-14 border-t border-border/60 pt-10" aria-labelledby="related-heading">
          <h2 id="related-heading" className="mb-7 text-xl font-extrabold">
            مقالات مرتبط
          </h2>
          <div className="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
            {related.map((a) => (
              <ArticleCard key={a.slug} article={a} />
            ))}
          </div>
        </section>
      </article>
    </>
  );
}
