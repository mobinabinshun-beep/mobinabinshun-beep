#include "nu_bubble_hunt.h"
#include <string.h>

static uint32_t nu_bubble_next(uint32_t *state) {
 *state = (*state * 1664525u) + 1013904223u;
 return *state;
}
static int32_t nu_bubble_abs(int32_t value) {
 return value < 0 ? -value : value;
}
static void nu_bubble_spawn(NU_BubbleHunt *g, uint32_t *rng,
                            NU_BubbleTarget *t) {
 uint32_t span_x, span_y, r;
 r = 25u + (nu_bubble_next(rng) % 15u);
 span_x = g->width > (uint16_t)(r * 2u) ?
          (uint32_t)g->width - r * 2u : 1u;
 span_y = g->height > (uint16_t)(r * 2u) ?
          (uint32_t)g->height - r * 2u : 1u;
 t->radius = (int32_t)r;
 t->x = (int32_t)r + (int32_t)(nu_bubble_next(rng) % span_x);
 t->y = (int32_t)r + (int32_t)(nu_bubble_next(rng) % span_y);
 t->vx = (int32_t)(nu_bubble_next(rng) % 681u) - 340;
 t->vy = (int32_t)(nu_bubble_next(rng) % 521u) - 260;
 if (t->vx == 0) t->vx = 120;
 if (t->vy == 0) t->vy = -120;
 t->rem_x = 0; t->rem_y = 0;
 t->id = ++g->next_target_id;
 t->active = 1u;
}
static void nu_bubble_fill(NU_BubbleHunt *g, uint32_t *rng) {
 unsigned int i;
 for (i = 0u; i < NU_BUBBLE_HUNT_MAX_TARGETS; ++i)
  nu_bubble_spawn(g, rng, &g->targets[i]);
}
int NU_BubbleHuntInit(NU_BubbleHunt *g, uint16_t width,
                      uint16_t height, uint8_t hp, uint32_t seed) {
 uint32_t rng;
 if (!g || width < 64u || height < 64u || hp > NU_BUBBLE_HUNT_MAX_HP)
  return 0;
 memset(g, 0, sizeof(*g));
 g->width = width; g->height = height; g->hp = hp; g->wave_number = 1u;
 rng = seed ? seed : 1u;
 g->rng_state = rng;
 nu_bubble_fill(g, &g->rng_state);
 return 1;
}
int NU_BubbleHuntTick(NU_BubbleHunt *g) {
 unsigned int i;
 if (!g || g->width < 64u || g->height < 64u) return 0;
 ++g->tick_count;
 for (i = 0u; i < NU_BUBBLE_HUNT_MAX_TARGETS; ++i) {
  NU_BubbleTarget *t = &g->targets[i];
  int32_t min_x, max_x, min_y, max_y;
  if (!t->active) continue;
  min_x = t->radius; max_x = (int32_t)g->width - t->radius;
  min_y = t->radius; max_y = (int32_t)g->height - t->radius;
  t->rem_x += t->vx; t->rem_y += t->vy;
  while (t->rem_x >= 1000) { ++t->x; t->rem_x -= 1000; }
  while (t->rem_x <= -1000) { --t->x; t->rem_x += 1000; }
  while (t->rem_y >= 1000) { ++t->y; t->rem_y -= 1000; }
  while (t->rem_y <= -1000) { --t->y; t->rem_y += 1000; }
  if (t->x < min_x) { t->x = min_x; t->rem_x = 0; t->vx = nu_bubble_abs(t->vx); }
  if (t->x > max_x) { t->x = max_x; t->rem_x = 0; t->vx = -nu_bubble_abs(t->vx); }
  if (t->y < min_y) { t->y = min_y; t->rem_y = 0; t->vy = nu_bubble_abs(t->vy); }
  if (t->y > max_y) { t->y = max_y; t->rem_y = 0; t->vy = -nu_bubble_abs(t->vy); }
 }
 return 1;
}
int NU_BubbleHuntActivate(NU_BubbleHunt *g, int32_t x, int32_t y,
                          NU_BubbleEvent *event) {
 unsigned int i;
 if (!g || !event || x < 0 || y < 0 ||
     x >= (int32_t)g->width || y >= (int32_t)g->height) return 0;
 memset(event, 0, sizeof(*event));
 for (i = 0u; i < NU_BUBBLE_HUNT_MAX_TARGETS; ++i) {
  NU_BubbleTarget *t = &g->targets[i];
  int32_t dx, dy;
  if (!t->active) continue;
  dx = x - t->x; dy = y - t->y;
  if (nu_bubble_abs(dx) > t->radius + 10 ||
      nu_bubble_abs(dy) > t->radius + 10 ||
      dx * dx + dy * dy > (t->radius + 10) * (t->radius + 10)) continue;
  event->target_id = t->id;
  t->active = 0u;
  event->hit = 1u; event->xp_delta = 1u;
  ++g->xp_earned; ++g->successful_hits;
  if (g->successful_hits == NU_BUBBLE_HUNT_HITS_PER_WAVE) {
   g->successful_hits = 0u; ++g->wave_number;
   event->wave_completed = 1u;
   if (g->hp < NU_BUBBLE_HUNT_MAX_HP) {
    ++g->hp; event->hp_restored = 1u;
   }
  }
  return 1;
 }
 return 1;
}
