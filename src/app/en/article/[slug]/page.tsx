import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { EnArticleView } from "@/components/blog/en-article-view";
import { englishArticles, getEnArticle } from "@/data/en";
import { siteAuthor, siteConfig } from "@/lib/site";

interface EnArticlePageProps {
  params: Promise<{ slug: string }>;
}

/** تولید استاتیک فقط برای مقاله‌های ترجمه‌شدهٔ انگلیسی */
export function generateStaticParams() {
  return englishArticles.map((a) => ({ slug: a.slug }));
}

export const dynamicParams = false;

export async function generateMetadata({ params }: EnArticlePageProps): Promise<Metadata> {
  const { slug } = await params;
  const article = getEnArticle(slug);
  if (!article) return {};

  return {
    title: article.title,
    description: article.excerpt,
    keywords: article.tags,
    alternates: {
      canonical: `${siteConfig.url}/en/article/${slug}`,
      languages: {
        en: `${siteConfig.url}/en/article/${slug}`,
        "fa-IR": `${siteConfig.url}/article/${slug}`,
      },
    },
    openGraph: {
      title: article.title,
      description: article.excerpt,
      url: `${siteConfig.url}/en/article/${slug}`,
      type: "article",
      images: [{ url: article.cover }],
    },
  };
}

export default async function EnArticlePage({ params }: EnArticlePageProps) {
  const { slug } = await params;
  const article = getEnArticle(slug);
  if (!article) notFound();

  const articleJsonLd = {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: article.title,
    description: article.excerpt,
    image: `${siteConfig.url}${article.cover}`,
    inLanguage: "en",
    author: {
      "@type": "Person",
      name: siteAuthor.latinName,
      url: `${siteConfig.url}${siteAuthor.slug}`,
      sameAs: [siteAuthor.telegram],
    },
    publisher: {
      "@type": "Organization",
      name: siteConfig.name,
      url: siteConfig.url,
    },
    mainEntityOfPage: `${siteConfig.url}/en/article/${article.slug}`,
    keywords: article.tags.join(", "),
  };

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(articleJsonLd) }}
      />
      <EnArticleView article={article} />
    </>
  );
}
