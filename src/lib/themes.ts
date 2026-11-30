// Theme registry. Colours, fonts, patterns and motion live in globals.css under html[data-theme="<id>"];
// this holds what scripts and components need. See docs/themes.md.

export const THEMES = [
  { id: 'light', name: 'Light', tagline: 'Porcelain day', greeting: 'Hi' },
  { id: 'dark', name: 'Dark', tagline: 'Midnight', greeting: 'Hi' },
  { id: 'thor', name: 'Thor', tagline: 'Storm over Asgard', greeting: 'Hail', art: 'A war hammer floating in a lightning storm' },
  { id: 'loki', name: 'Loki', tagline: 'The Sacred Timeline', greeting: 'Glorious purpose', art: 'A glowing timeline branching through a green void' },
  { id: 'ironman', name: 'Iron Man', tagline: 'Arc reactor online', greeting: 'Welcome back', art: 'A reactor powering up inside red and gold armour' },
  { id: 'captain', name: 'Captain America', tagline: 'The first avenger', greeting: 'At ease', art: 'A star-and-stripes shield at dawn' },
  { id: 'doom', name: 'Doctor Doom', tagline: 'Ruler of Latveria', greeting: 'Doom greets you', art: 'A crowned iron mask in a circle of green sorcery' },
  { id: 'spiderman', name: 'Spider-Man', tagline: 'Your friendly neighbourhood', greeting: 'Hey', art: 'A spider on its web above a city at night' },
] as const;

export type ThemeId = (typeof THEMES)[number]['id'];
export type ThemeChoice = ThemeId | 'system';

export const THEME_KEY = 'app-theme';
const LEGACY_KEY = 'theme'; // read once so choices saved before character themes carry over

export const isChoice = (v: unknown): v is ThemeChoice => v === 'system' || THEMES.some((t) => t.id === v);
export const themeOf = (id: ThemeId) => THEMES.find((t) => t.id === id)!;

// Runs in <head> before paint, so the saved theme applies without a flash. Bad or missing value: match the device.
export const themeScript = `(function(){try{var ids=${JSON.stringify(THEMES.map((t) => t.id))};var t=localStorage.getItem('${THEME_KEY}')||localStorage.getItem('${LEGACY_KEY}');if(ids.indexOf(t)<0)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t;}catch(e){}})();`;

export function readChoice(): ThemeChoice {
  try {
    const t = localStorage.getItem(THEME_KEY) ?? localStorage.getItem(LEGACY_KEY);
    return isChoice(t) ? t : 'system';
  } catch {
    return 'system';
  }
}
