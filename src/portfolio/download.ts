import { readFile } from 'node:fs/promises';

export async function GET() {
  const pdf = await readFile('src/portfolio/amirhossein-naeimi-cv.pdf');
  return new Response(pdf, { headers: { 'Content-Type': 'application/pdf' } });
}
