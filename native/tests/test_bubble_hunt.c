#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../nu_bubble_hunt.h"

int main(void) {
 NU_BubbleHunt a, b, capped;
 NU_BubbleEvent event;
 unsigned int i;
 assert(NU_BubbleHuntInit(&a, 640u, 480u, 9u, 12345u));
 assert(NU_BubbleHuntInit(&b, 640u, 480u, 9u, 12345u));
 for (i = 0u; i < NU_BUBBLE_HUNT_MAX_TARGETS; ++i) {
  assert(a.targets[i].x == b.targets[i].x);
  assert(a.targets[i].y == b.targets[i].y);
  assert(a.targets[i].x >= 38 && a.targets[i].x <= 602);
  assert(a.targets[i].y >= 70 && a.targets[i].y <= 442);
  assert(a.targets[i].id == b.targets[i].id);
 }
 for (i=0u;i<NU_BUBBLE_HUNT_MAX_TARGETS;++i) {
  unsigned int j;
  for (j=i+1u;j<NU_BUBBLE_HUNT_MAX_TARGETS;++j) {
   int32_t dx=a.targets[i].x-a.targets[j].x;
   int32_t dy=a.targets[i].y-a.targets[j].y;
   assert(dx*dx+dy*dy >= 23*23);
  }
 }
 assert(!NU_BubbleHuntInit(&a, 10u, 480u, 9u, 1u));
 assert(!NU_BubbleHuntInit(&a, 640u, 480u, 11u, 1u));
 for (i = 0u; i < 1000u; ++i) {
  unsigned int j;
  assert(NU_BubbleHuntTick(&b));
  for (j = 0u; j < NU_BUBBLE_HUNT_MAX_TARGETS; ++j) {
   assert(b.targets[j].y >= 55);
   assert(b.targets[j].y <= (int32_t)b.height - b.targets[j].radius - 40);
  }
 }
 assert(NU_BubbleHuntInit(&a, 640u, 480u, 9u, 77u));
 assert(NU_BubbleHuntActivate(&a, 0, 0, &event));
 assert(!event.hit && a.xp_earned == 0u);
 for (i = 0u; i < 10u; ++i) {
  unsigned int j; int found = 0;
  memset(&event, 0, sizeof(event));
  for (j = 0u; j < NU_BUBBLE_HUNT_MAX_TARGETS; ++j) {
   NU_BubbleTarget *t = &a.targets[j];
   if (t->active) {
    uint32_t expected_id = t->id;
    assert(NU_BubbleHuntActivate(&a, t->x, t->y, &event));
    assert(event.target_id == expected_id);
    found = event.hit != 0u; break;
   }
  }
  assert(found);
  assert(event.xp_delta == 1u);
  if (i < 9u) assert(!event.wave_completed && !event.hp_restored);
 }
 assert(a.xp_earned == 10u);
 for (i = 0u; i < NU_BUBBLE_HUNT_MAX_TARGETS; ++i)
  assert(!a.targets[i].active);
 assert(a.wave_number == 2u);
 assert(a.hp == 10u);
 assert(event.wave_completed && event.hp_restored);
 assert(NU_BubbleHuntActivate(&a, -1, 0, &event) == 0);
 assert(NU_BubbleHuntInit(&capped, 640u, 480u, 10u, 88u));
 for (i = 0u; i < 10u; ++i) {
  unsigned int j;
  for (j = 0u; j < NU_BUBBLE_HUNT_MAX_TARGETS; ++j) {
   if (capped.targets[j].active) {
    assert(NU_BubbleHuntActivate(&capped, capped.targets[j].x,
                                 capped.targets[j].y, &event));
    break;
   }
  }
  assert(event.hit);
 }
 assert(event.wave_completed && !event.hp_restored && capped.hp == 10u);
 assert(NU_BubbleHuntTick(&a));
 puts("N.U Bubble Hunt native model tests passed");
 return 0;
}
