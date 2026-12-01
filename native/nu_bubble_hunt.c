#include "nu_bubble_hunt.h"
#include <string.h>

static uint32_t nu_bubble_next(uint32_t *state) {
 *state = (*state * 1664525u) + 1013904223u;
 return *state;
}
static int32_t nu_bubble_abs(int32_t value) {
 return value < 0 ? -value : value;
}
static int nu_bubble_separated(const int32_t *xs,const int32_t *ys,
                               unsigned int count,int32_t x,int32_t y,
                               int32_t gap) {
 unsigned int i;
 for (i=0u;i<count;++i) {
  int32_t dx=x-xs[i],dy=y-ys[i];
  if (dx*dx+dy*dy < gap*gap) return 0;
 }
 return 1;
}
static void nu_bubble_spawn_at(NU_BubbleHunt *g,uint32_t *rng,
                               NU_BubbleTarget *t,int32_t x,int32_t y) {
 uint32_t r;
 r=25u+(nu_bubble_next(rng)%15u);
 t->radius=(int32_t)r; t->x=x; t->y=y;
 t->vx=(int32_t)(nu_bubble_next(rng)%681u)-340;
 t->vy=(int32_t)(nu_bubble_next(rng)%521u)-260;
 t->rem_x=0; t->rem_y=0;
 t->id=++g->next_target_id; t->active=1u;
}
static void nu_bubble_fill(NU_BubbleHunt *g,uint32_t *rng) {
 int32_t xs[NU_BUBBLE_HUNT_MAX_TARGETS],ys[NU_BUBBLE_HUNT_MAX_TARGETS];
 int32_t margin,min_gap,fallback_gap,max_x,max_y;
 unsigned int i;
 margin=(int32_t)((uint32_t)g->height*8u/100u);
 if (margin<26) margin=26; if (margin>44) margin=44;
 min_gap=(int32_t)((uint32_t)g->width*75u/1000u);
 if (min_gap<26) min_gap=26; if (min_gap>54) min_gap=54;
 fallback_gap=min_gap*48/100;
 max_x=(int32_t)g->width-margin;
 max_y=(int32_t)g->height-margin;
 for (i=0u;i<NU_BUBBLE_HUNT_MAX_TARGETS;++i) {
  unsigned int attempt; int found=0; int32_t x=margin,y=70;
  for (attempt=0u;attempt<2400u;++attempt) {
   x=margin+(int32_t)(nu_bubble_next(rng)%(uint32_t)(max_x-margin+1));
   y=70+(int32_t)(nu_bubble_next(rng)%(uint32_t)(max_y-70+1));
   if (nu_bubble_separated(xs,ys,i,x,y,min_gap)) { found=1; break; }
  }
  if (!found) {
   for (attempt=0u;attempt<1600u;++attempt) {
    x=margin+(int32_t)(nu_bubble_next(rng)%(uint32_t)(max_x-margin+1));
    y=70+(int32_t)(nu_bubble_next(rng)%(uint32_t)(max_y-70+1));
    if (nu_bubble_separated(xs,ys,i,x,y,fallback_gap)) { found=1; break; }
   }
  }
  if (!found) {
   x=margin+(int32_t)(i%5u)*(max_x-margin)/4;
   y=70+(int32_t)(i/5u)*(max_y-70);
  }
  xs[i]=x; ys[i]=y;
  nu_bubble_spawn_at(g,rng,&g->targets[i],x,y);
 }
}
int NU_BubbleHuntInit(NU_BubbleHunt *g, uint16_t width,
                      uint16_t height, uint8_t hp, uint32_t seed) {
 uint32_t rng;
 if (!g || width < 80u || height < 120u || hp > NU_BUBBLE_HUNT_MAX_HP)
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
  min_x = 55; max_x = (int32_t)g->height - t->radius - 40;
  min_y = min_x; max_y = max_x;
  t->rem_x += t->vx; t->rem_y += t->vy;
  while (t->rem_x >= 1000) { ++t->x; t->rem_x -= 1000; }
  while (t->rem_x <= -1000) { --t->x; t->rem_x += 1000; }
  while (t->rem_y >= 1000) { ++t->y; t->rem_y -= 1000; }
  while (t->rem_y <= -1000) { --t->y; t->rem_y += 1000; }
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
