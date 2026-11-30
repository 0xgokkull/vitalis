import type { Metadata, Viewport } from 'next';
import { Bangers, Bricolage_Grotesque, Cinzel, Figtree, Marcellus, Orbitron, Oswald, Pirata_One } from 'next/font/google';
import './globals.css';
import { Ambient } from '@/components/Ambient';
import { ThemeArt } from '@/components/ThemeSwitch';
import { themeScript } from '@/lib/themes';

const bricolage = Bricolage_Grotesque({ variable: '--font-bricolage', subsets: ['latin'] });
const figtree = Figtree({ variable: '--font-figtree', subsets: ['latin'] });
// Character theme faces: declared but not preloaded, so a file downloads only when its theme shows it.
const cinzel = Cinzel({ variable: '--font-cinzel', subsets: ['latin'], preload: false });
const marcellus = Marcellus({ variable: '--font-marcellus', subsets: ['latin'], weight: '400', preload: false });
const orbitron = Orbitron({ variable: '--font-orbitron', subsets: ['latin'], preload: false });
const pirata = Pirata_One({ variable: '--font-pirata', subsets: ['latin'], weight: '400', preload: false });
const oswald = Oswald({ variable: '--font-oswald', subsets: ['latin'], preload: false });
const bangers = Bangers({ variable: '--font-bangers', subsets: ['latin'], weight: '400', preload: false });
const fonts = [bricolage, figtree, cinzel, marcellus, orbitron, oswald, pirata, bangers].map((f) => f.variable).join(' ');

const description =
  'Vitalis turns your Fitbit band data into one 24-hour view of your sleep, heart and movement, with a coach that answers from your own numbers.';

// Absolute base for share images: the configured URL, else Vercel's production domain.
const siteUrl =
  process.env.NEXTAUTH_URL ??
  (process.env.VERCEL_PROJECT_PRODUCTION_URL ? `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}` : 'http://localhost:3000');

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: { default: 'Vitalis', template: '%s · Vitalis' },
  description,
  applicationName: 'Vitalis',
  keywords: ['Vitalis', 'Fitbit', 'sleep tracking', 'heart rate', 'HRV', 'health dashboard', 'Google Health'],
  appleWebApp: { capable: true, title: 'Vitalis', statusBarStyle: 'default' },
  openGraph: {
    type: 'website',
    siteName: 'Vitalis',
    title: 'Vitalis: your sleep, heart and movement around the clock',
    description,
    url: '/',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Vitalis: your sleep, heart and movement around the clock',
    description,
  },
  robots: { index: true, follow: true },
};

export const viewport: Viewport = {
  themeColor: [
    { media: '(prefers-color-scheme: light)', color: '#eef1f5' },
    { media: '(prefers-color-scheme: dark)', color: '#0e1424' },
  ],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={fonts} suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themeScript }} />
      </head>
      <body className="min-h-screen">
        <Ambient />
        <ThemeArt />
        {children}
      </body>
    </html>
  );
}
