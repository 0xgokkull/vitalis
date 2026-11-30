'use client';

import { useRef, useState, useSyncExternalStore } from 'react';
import { motion } from 'motion/react';
import { THEMES, THEME_KEY, readChoice, themeOf, type ThemeChoice, type ThemeId } from '../lib/themes';

const prefersDark = () => matchMedia('(prefers-color-scheme: dark)');
const resolve = (c: ThemeChoice): ThemeId => (c === 'system' ? (prefersDark().matches ? 'dark' : 'light') : c);

// One store shared by every useTheme(), kept in step with other tabs through the storage event.
let current: ThemeChoice | null = null;
let shiftTimer: ReturnType<typeof setTimeout> | undefined;
const listeners = new Set<() => void>();
const getChoice = () => (current ??= readChoice());
const notify = () => listeners.forEach((l) => l());

function apply(c: ThemeChoice, animate = false) {
  const root = document.documentElement;
  const id = resolve(c);
  if (root.dataset.theme === id) return;
  root.dataset.theme = id;
  if (!animate) return;
  // Plays the theme's switch animation in CSS (none under reduced motion).
  root.dataset.themeShift = '';
  clearTimeout(shiftTimer);
  shiftTimer = setTimeout(() => delete root.dataset.themeShift, 1000);
}

function setTheme(c: ThemeChoice) {
  current = c;
  apply(c, true);
  try {
    localStorage.setItem(THEME_KEY, c);
  } catch {}
  notify();
}

const onStorage = (e: StorageEvent) => {
  if (e.key !== THEME_KEY && e.key !== null) return; // null: storage cleared
  current = readChoice();
  apply(current);
  notify();
};
const onScheme = () => getChoice() === 'system' && apply('system');

function subscribe(l: () => void) {
  if (!listeners.size) {
    window.addEventListener('storage', onStorage);
    prefersDark().addEventListener('change', onScheme);
  }
  listeners.add(l);
  return () => {
    listeners.delete(l);
    if (listeners.size) return;
    window.removeEventListener('storage', onStorage);
    prefersDark().removeEventListener('change', onScheme);
  };
}

export function useTheme() {
  const choice = useSyncExternalStore(subscribe, getChoice, () => 'system' as ThemeChoice);
  // `theme` is undefined while following the device, which is light or dark.
  return { choice, theme: choice === 'system' ? undefined : themeOf(choice), setTheme, themes: THEMES };
}

// Character art: public/themes/<id>/hero.webp when supplied, else the built-in animated hero.svg, else the emblem.
function Art({ id, alt, className }: { id: ThemeId; alt: string; className?: string }) {
  return (
    // eslint-disable-next-line @next/next/no-img-element -- plain img so a missing hero.webp can fall back to the emblem
    <img
      src={`/themes/${id}/hero.webp`}
      alt={alt}
      className={className}
      decoding="async"
      onError={(e) => {
        const img = e.currentTarget;
        if (img.src.endsWith('/hero.webp')) img.src = `/themes/${id}/hero.svg`;
        else if (!img.src.endsWith('/icon.svg')) img.src = `/themes/${id}/icon.svg`;
      }}
    />
  );
}

export function ThemeArt() {
  const { theme } = useTheme();
  if (!theme || !('art' in theme)) return null;
  return <Art key={theme.id} id={theme.id} alt={`${theme.name} theme artwork: ${theme.art.toLowerCase()}`} className="theme-art" />;
}

const OPTIONS: { value: ThemeChoice; label: string; icon: React.ReactNode }[] = [
  {
    value: 'light',
    label: 'Light',
    icon: (
      <svg viewBox="0 0 16 16" className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden>
        <circle cx="8" cy="8" r="3" />
        <path d="M8 1.5v1.5M8 13v1.5M1.5 8H3M13 8h1.5M3.4 3.4l1 1M11.6 11.6l1 1M3.4 12.6l1-1M11.6 4.4l1-1" strokeLinecap="round" />
      </svg>
    ),
  },
  {
    value: 'dark',
    label: 'Dark',
    icon: (
      <svg viewBox="0 0 16 16" className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden>
        <path d="M13.5 9.5A5.5 5.5 0 0 1 6.5 2.5a5.5 5.5 0 1 0 7 7Z" strokeLinejoin="round" />
      </svg>
    ),
  },
  {
    value: 'system',
    label: 'Match device',
    icon: (
      <svg viewBox="0 0 16 16" className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden>
        <rect x="2" y="3" width="12" height="8" rx="1.5" />
        <path d="M6 13.5h4" strokeLinecap="round" />
      </svg>
    ),
  },
];

const BARS = ['bg-sleep h-[55%]', 'bg-heart h-[85%]', 'bg-move h-[40%]', 'bg-awake h-[70%]', 'bg-breath h-full'];

const pill = <motion.span layoutId="theme-pill" className="absolute inset-0 rounded-full bg-surface-2" transition={{ type: 'spring', stiffness: 500, damping: 35 }} />;

export function ThemeSwitch() {
  const { choice, theme } = useTheme();
  const character = !!theme && 'art' in theme;
  const dialog = useRef<HTMLDialogElement>(null);
  const [open, setOpen] = useState(false);

  return (
    <div className="relative flex items-center gap-0.5 p-1 rounded-full bg-surface">
      <div role="radiogroup" aria-label="Theme" className="contents">
        {OPTIONS.map((o) => (
          <button
            key={o.value}
            role="radio"
            aria-checked={choice === o.value}
            aria-label={o.label}
            title={o.label}
            onClick={() => {
              // Phones show only the current choice; tapping it moves to the next one.
              const narrow = !matchMedia('(min-width: 640px)').matches;
              setTheme(narrow && choice === o.value ? OPTIONS[(OPTIONS.indexOf(o) + 1) % OPTIONS.length].value : o.value);
            }}
            className={`relative w-8 h-8 rounded-full place-items-center transition-colors ${choice === o.value ? 'grid text-ink' : 'hidden sm:grid text-muted hover:text-ink-2'}`}
          >
            {choice === o.value && pill}
            <span className="relative">{o.icon}</span>
          </button>
        ))}
      </div>
      <button
        aria-haspopup="dialog"
        aria-label={character ? `Theme: ${theme.name}. Choose a theme` : 'Choose a theme'}
        title="Themes"
        onClick={() => {
          setOpen(true);
          dialog.current?.showModal();
        }}
        className={`relative w-8 h-8 rounded-full grid place-items-center transition-colors ${character ? 'text-accent' : 'text-muted hover:text-ink-2'}`}
      >
        {character && pill}
        {character ? (
          <span className="relative w-4 h-4 bg-current theme-emblem" aria-hidden />
        ) : (
          <svg viewBox="0 0 16 16" className="relative w-4 h-4" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden>
            <path d="M8 1.5a6.5 6.5 0 1 0 0 13c1 0 1.3-.8.8-1.5-.6-.8-.2-1.8.8-1.8h1.6a3.3 3.3 0 0 0 3.3-3.3C14.5 4.3 11.6 1.5 8 1.5Z" strokeLinejoin="round" />
            <circle cx="4.8" cy="7.5" r=".9" fill="currentColor" stroke="none" />
            <circle cx="7" cy="4.6" r=".9" fill="currentColor" stroke="none" />
            <circle cx="10.4" cy="5.2" r=".9" fill="currentColor" stroke="none" />
          </svg>
        )}
      </button>

      <dialog
        ref={dialog}
        aria-labelledby="theme-picker-title"
        onClose={() => setOpen(false)}
        onClick={(e) => e.target === e.currentTarget && dialog.current?.close()}
        className="m-auto w-[min(calc(100%-2rem),46rem)] max-h-[calc(100dvh-2rem)] rounded-3xl bg-surface text-ink p-5 sm:p-6 shadow-2xl backdrop:bg-black/60 backdrop:backdrop-blur-sm"
      >
        <div className="flex items-center justify-between gap-4">
          <h2 id="theme-picker-title" className="font-display text-xl font-semibold">Themes</h2>
          <button onClick={() => dialog.current?.close()} aria-label="Close" className="w-9 h-9 rounded-full grid place-items-center text-muted hover:text-ink hover:bg-surface-2">
            <svg viewBox="0 0 16 16" className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden>
              <path d="m4 4 8 8M12 4l-8 8" strokeLinecap="round" />
            </svg>
          </button>
        </div>
        {open && (
          <div className="mt-4 grid grid-cols-2 sm:grid-cols-3 gap-3">
            {THEMES.map((t) => (
              // data-theme scopes the card to its own tokens, so it is a live preview.
              <button
                key={t.id}
                data-theme={t.id}
                aria-pressed={choice === t.id}
                onClick={() => {
                  setTheme(t.id);
                  dialog.current?.close();
                }}
                className={`text-left rounded-2xl p-2 bg-bg text-ink transition-transform hover:-translate-y-0.5 ring-offset-2 ring-offset-[var(--bg)] ${choice === t.id ? 'ring-2 ring-accent' : ''}`}
              >
                <span className="relative block h-24 rounded-xl overflow-hidden" style={{ backgroundImage: 'var(--pattern)', backgroundSize: 'var(--pattern-size)' }}>
                  <span className="panel absolute z-10 left-2 top-2 bottom-2 w-[48%] p-2 pt-3 flex flex-col justify-between">
                    <span className="fig text-xl leading-none font-semibold">72</span>
                    <span className="flex items-end gap-1 h-6" aria-hidden>
                      {BARS.map((b) => (
                        <span key={b} className={`flex-1 rounded-sm ${b}`} />
                      ))}
                    </span>
                  </span>
                  {'art' in t ? (
                    <Art id={t.id} alt={`${t.art}, preview`} className="absolute inset-0 w-full h-full object-cover object-[62%_30%]" />
                  ) : (
                    <span className="absolute right-3 top-1/2 -translate-y-1/2 text-ink-2 scale-[2.2]">{OPTIONS.find((o) => o.value === t.id)?.icon}</span>
                  )}
                </span>
                <span className="block mt-2 px-1 font-display text-base font-semibold leading-tight">{t.name}</span>
                <span className="block px-1 pb-1 text-xs text-muted">{t.tagline}</span>
              </button>
            ))}
          </div>
        )}
      </dialog>
    </div>
  );
}
