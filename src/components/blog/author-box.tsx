import Link from "next/link";
import { ArrowLeft, User } from "lucide-react";
import { siteAuthor } from "@/lib/site";

/**
 * باکس نویسنده در انتهای مقاله‌ها — سیگنال E-E-A-T برای گوگل
 * (نویسندهٔ واقعی + لینک به صفحهٔ معرفی کامل)
 */
export function AuthorBox() {
  return (
    <div className="mt-10 rounded-xl border border-border/70 bg-card p-5 sm:p-6">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center">
        <span
          className="flex h-14 w-14 shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-primary/20 to-primary/5 text-2xl font-extrabold text-primary"
          aria-hidden="true"
        >
          {siteAuthor.name.charAt(0)}
        </span>
        <div className="min-w-0 flex-1">
          <p className="flex items-center gap-1.5 text-xs font-medium text-muted-foreground">
            <User className="h-3.5 w-3.5" aria-hidden="true" />
            نویسنده
          </p>
          <p className="mt-0.5 text-base font-extrabold text-foreground">{siteAuthor.name}</p>
          <p className="mt-1 text-sm leading-7 text-muted-foreground">{siteAuthor.bioShort}</p>
        </div>
        <Link
          href={siteAuthor.slug}
          className="inline-flex shrink-0 items-center gap-1.5 rounded-lg border border-border bg-background px-4 py-2 text-sm font-bold transition-colors hover:bg-muted"
        >
          دربارهٔ نویسنده
          <ArrowLeft className="h-4 w-4" aria-hidden="true" />
        </Link>
      </div>
    </div>
  );
}
