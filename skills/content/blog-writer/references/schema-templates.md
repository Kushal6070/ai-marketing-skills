# Schema Templates for Blog Posts

JSON-LD blocks used by the blog-writer skill. Replace `example.com`, `[Product]`, and the logo URL with values from the product marketing context file.

## Required on every post

**Article:**
```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "[Post Title]",
  "author": { "@type": "Person", "name": "[Author]" },
  "datePublished": "[YYYY-MM-DD]",
  "dateModified": "[YYYY-MM-DD]",
  "image": "[Banner URL]",
  "publisher": {
    "@type": "Organization",
    "name": "[Product]",
    "logo": { "@type": "ImageObject", "url": "https://example.com/logo.png" }
  }
}
```

**BreadcrumbList:**
```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://example.com" },
    { "@type": "ListItem", "position": 2, "name": "Blog", "item": "https://example.com/blog" },
    { "@type": "ListItem", "position": 3, "name": "[Title]", "item": "https://example.com/blog/[slug]" }
  ]
}
```

**FAQPage** (every post has FAQs):
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "[Q]", "acceptedAnswer": { "@type": "Answer", "text": "[A]" } }
  ]
}
```

Replace `example.com`, `[Product]`, and the logo URL with values from the context file.

## Type-specific schema

| Type | Additional schema |
|------|-------------------|
| Product listicle | `ItemList` with position / name / url per tool |
| X vs Y | `ItemList` with position / name / url per tool |
| Tool review | `Review` with `itemReviewed` (`SoftwareApplication`), `author`, `reviewBody` |
