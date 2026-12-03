'use client';

import { motion } from 'motion/react';
import type { Exercise } from '../types/dashboard';
import { distance, t12 } from '../lib/format';

// The day's logged workouts, each by name. Animates in when scrolled to.
export function Workouts({ exercises, isToday }: { exercises: Exercise[]; isToday: boolean }) {
  if (!exercises.length) return null;
  const total = exercises.reduce((s, e) => s + e.activeMinutes, 0);
  return (
    <section className="panel p-6 sm:p-8" aria-labelledby="workouts-title">
      <motion.div initial={{ opacity: 0, y: 12 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true, amount: 0.6 }} transition={{ duration: 0.4 }}>
        <h2 id="workouts-title" className="font-display text-2xl font-semibold tracking-tight">
          Nice work{isToday ? ' today' : ''} <span aria-hidden>👏</span>
        </h2>
        <p className="mt-1 text-ink-2">
          {exercises.length === 1 ? '1 workout' : `${exercises.length} workouts`}, {total} active minutes.
        </p>
      </motion.div>
      <ul className="mt-6 grid gap-3 sm:grid-cols-2">
        {exercises.map((e, i) => (
          <motion.li
            key={i}
            className="rounded-2xl bg-surface-2 p-4 flex items-center gap-4"
            initial={{ opacity: 0, y: 16 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, amount: 0.5 }}
            transition={{ delay: 0.1 + i * 0.08, type: 'spring', stiffness: 260, damping: 24 }}
          >
            <motion.span
              className="w-10 h-10 shrink-0 rounded-full bg-move/20 text-move grid place-items-center"
              initial={{ scale: 0 }}
              whileInView={{ scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: 0.3 + i * 0.08, type: 'spring', stiffness: 400, damping: 15 }}
              aria-hidden
            >
              <svg viewBox="0 0 16 16" className="w-5 h-5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <path d="m3.5 8.5 3 3 6-7" />
              </svg>
            </motion.span>
            <div className="min-w-0">
              <p className="font-display font-semibold text-lg text-ink truncate">{e.name}</p>
              <p className="text-sm text-ink-2">
                {t12(e.start)} – {t12(e.end)} · {e.activeMinutes} min
                {e.distanceMm ? ` · ${distance(e.distanceMm, 'km')}` : ''}
                {e.kcal != null && ` · ${Math.round(e.kcal)} kcal`}
                {e.avgHr != null && ` · ${e.avgHr} bpm avg`}
              </p>
            </div>
          </motion.li>
        ))}
      </ul>
    </section>
  );
}
