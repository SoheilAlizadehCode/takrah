import type { MetadataRoute } from "next";
import { articles } from "@/data";
import { englishArticles, EN_NAV_CATEGORY_IDS } from "@/data/en";
import { categories, hrefs, staticPages, siteConfig } from "@/lib/site";
import { studentBooks } from "@/lib/student";
import { aiTools } from "@/lib/tools-directory";

/**
 * سایت‌مپ پویا — با اضافه شدن هر مقاله جدید در src/data،
 * آدرس آن به‌صورت خودکار در همین مسیر /sitemap.xml منتشر می‌شود.
 */
export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();

  return [
    {
      url: siteConfig.url,
      lastModified: now,
      changeFrequency: "daily",
      priority: 1,
    },
    // صفحه پکیج‌ها و دموهای زنده
    {
      url: `${siteConfig.url}/packages`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.9,
    },
    // صفحات دسته‌بندی
    ...categories.map((c) => ({
      url: `${siteConfig.url}${hrefs.category(c.id)}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.8,
    })),
    // بخش دانش‌آموز: کتابخانه + دانلود + صفحات کتاب‌های درسی
    {
      url: `${siteConfig.url}${hrefs.studentHome}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.9,
    },
    {
      url: `${siteConfig.url}/student/download`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.8,
    },
    ...studentBooks.map((b) => ({
      url: `${siteConfig.url}${hrefs.studentBook(b.slug)}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.8,
    })),
    // دایرهٔ ابزارها: صفحهٔ اصلی + پروفایل هر ابزار
    {
      url: `${siteConfig.url}${hrefs.toolsHome}`,
      lastModified: now,
      changeFrequency: "daily" as const,
      priority: 0.9,
    },
    ...aiTools.map((t) => ({
      url: `${siteConfig.url}${hrefs.aiTool(t.slug)}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.8,
    })),
    // مقالات
    ...articles.map((a) => ({
      url: `${siteConfig.url}${hrefs.article(a.slug)}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.7,
    })),
    // ─── نسخهٔ انگلیسی (/en) با hreflang فارسی↔انگلیسی ───
    {
      url: `${siteConfig.url}/en`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.7,
      alternates: {
        languages: {
          en: `${siteConfig.url}/en`,
          "fa-IR": siteConfig.url,
        },
      },
    },
    ...englishArticles.map((a) => ({
      url: `${siteConfig.url}/en/article/${a.slug}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.6,
      alternates: {
        languages: {
          en: `${siteConfig.url}/en/article/${a.slug}`,
          "fa-IR": `${siteConfig.url}${hrefs.article(a.slug)}`,
        },
      },
    })),
    // دسته‌بندی‌های نسخهٔ انگلیسی (بدون «دانش‌آموز»)
    ...EN_NAV_CATEGORY_IDS.map((id) => ({
      url: `${siteConfig.url}/en/category/${id}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.5,
      alternates: {
        languages: {
          en: `${siteConfig.url}/en/category/${id}`,
          "fa-IR": `${siteConfig.url}/category/${id}`,
        },
      },
    })),
    // صفحهٔ نویسنده (E-E-A-T)
    {
      url: `${siteConfig.url}/author`,
      lastModified: now,
      changeFrequency: "monthly" as const,
      priority: 0.5,
    },
    // صفحات ثابت
    ...staticPages.map((p) => ({
      url: `${siteConfig.url}${hrefs.page(p.id)}`,
      lastModified: now,
      changeFrequency: "monthly" as const,
      priority: 0.3,
    })),
  ];
}
