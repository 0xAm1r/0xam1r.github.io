/* ============================================================
   ABOUT PAGE CONTENT.

   Written from Amir's own answers, kept close to his wording.
   Short sentences, no hedging, no tidy endings — matching how he
   writes on the blog. Edit freely; this is his page.
   ============================================================ */

export interface AboutBlock { title: string; paragraphs: string[] }
export interface AboutLink  { label: string; href: string }

export const about = {
  /* Optional portrait for the left rail.
     Drop an image in public/ and set this to e.g. '/portrait.jpg'. */
  photo: '',
  photoAlt: '',

  blurb: 'Computer engineer in Rasht, Iran. Interested in where machine learning meets neuroscience.',

  blocks: [
    {
      title: 'Background',
      paragraphs: [
        'I studied computer engineering at ACECR in Rasht and finished in 2019. ' +
          'Then three years of freelance web development. Building applications, ' +
          'keeping them running, handling the SSL and the security patches.',
        'From 2022 to 2024 I taught English to Navy recruits during military ' +
          'service. I wrote the curriculum and the materials.',
        'I moved from web development toward machine learning because I wanted ' +
          'to work on problems with more scientific depth and impact.',
      ],
    },
    {
      title: 'What I want',
      paragraphs: [
        'I want to work in the fields that bring machine learning and neuroscience ' +
          'together. The connection between biology and AI is what attracts me most.',
      ],
    },
    {
      title: 'Obsession',
      paragraphs: [
        'I keep coming back to one question: which ideas from biological intelligence ' +
          'can help us build better learning systems?',
      ],
    },
  ] satisfies AboutBlock[],

  elsewhere: [
    { label: 'GitHub',  href: 'https://github.com/0xAm1r' },
    { label: 'Twitter', href: 'https://twitter.com/realamirnaeimi' },
    { label: 'Writing', href: '/blog' },
  ] satisfies AboutLink[],
};
