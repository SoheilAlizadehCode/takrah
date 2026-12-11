import type { Article } from "@/lib/blog-types";
import { articles1 } from "./articles-1";
import { articles2 } from "./articles-2";
import { articles3 } from "./articles-3";
import { articles4 } from "./articles-4";
import { articles5 } from "./articles-5";
import { articles6 } from "./articles-6";
import { articles7 } from "./articles-7";
import { articles8 } from "./articles-8";
import { articles9 } from "./articles-9";
import { articles10 } from "./articles-10";
import { articles11 } from "./articles-11";
import { articles12 } from "./articles-12";
import { articles13 } from "./articles-13";
import { articles14 } from "./articles-14";
import { articles15 } from "./articles-15";
import { articles16 } from "./articles-16";
import { articles17 } from "./articles-17";
import { articles18 } from "./articles-18";
import { articles19 } from "./articles-19";
import { articles20 } from "./articles-20";

export const articles: Article[] = [
  ...articles1,
  ...articles2,
  ...articles3,
  ...articles4,
  ...articles5,
  ...articles6,
  ...articles7,
  ...articles8,
  ...articles9,
  ...articles10,
  ...articles11,
  ...articles12,
  ...articles13,
  ...articles14,
  ...articles15,
  ...articles16,
  ...articles17,
  ...articles18,
  ...articles19,
  ...articles20,
];

export const getArticle = (slug: string): Article | undefined =>
  articles.find((a) => a.slug === slug);

export const getByCategory = (categoryId: string): Article[] =>
  articles.filter((a) => a.category === categoryId);

/** مقاله‌های یک کتاب درسی بخش دانش‌آموز (بر اساس فیلد book مقاله) */
export const getBookArticles = (bookSlug: string): Article[] =>
  articles.filter((a) => a.book === bookSlug);

export const getFeatured = (): Article =>
  articles.find((a) => a.featured) ?? articles[0];

/** مقالات مرتبط: ابتدا هم‌دسته‌ها، سپس بقیه */
export const getRelated = (article: Article, count = 3): Article[] => {
  const sameCategory = articles.filter(
    (a) => a.slug !== article.slug && a.category === article.category,
  );
  const others = articles.filter(
    (a) => a.slug !== article.slug && a.category !== article.category,
  );
  return [...sameCategory, ...others].slice(0, count);
};

export const searchArticles = (query: string): Article[] => {
  const q = query.trim().toLowerCase();
  if (!q) return [];
  return articles.filter((a) => {
    const hay = [a.title, a.excerpt, ...a.tags].join(" ").toLowerCase();
    return q.split(/\s+/).every((word) => hay.includes(word));
  });
};
