import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { homePath, publishPortfolio } from './src/site.mjs';

// Keep optional routes outside Astro's auto-published pages and public directories.
const portfolio = {
  name: 'portfolio',
  hooks: {
    'astro:config:setup'({ injectRoute }) {
      injectRoute({ pattern: '/', entrypoint: './src/portfolio/index.astro' });
      injectRoute({ pattern: '/about', entrypoint: './src/portfolio/about.astro' });
      injectRoute({ pattern: '/amirhossein-naeimi-cv.pdf', entrypoint: './src/portfolio/download.ts' });
    },
  },
};

export default defineConfig({
  site: 'https://am1r.net',
  redirects: publishPortfolio ? {} : { '/': homePath },
  integrations: [
    publishPortfolio && portfolio,
    sitemap({ filter: (url) => publishPortfolio || new URL(url).pathname.startsWith('/blog/') }),
  ],
});
