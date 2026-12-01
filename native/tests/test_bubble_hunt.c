#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../nu_bubble_hunt.h"

int main(void) {
 NU_BubbleHunt a, b;
 NU_BubbleEvent event;
 unsigned int i;
 assert(NU_BubbleHuntInit(&a, 640u, 480u, 9u, 12345u));
 assert(NU_BubbleHuntInit(&b, 640u, 480u, 9u, 12345u));
 for (i = 0u; i < NU_BUBBLE_HUNT_MAX_TARGETS; ++i) {
  assert(a.targets[i].x == b.targets[i].x);
  assert(a.targets[i].y == b.targets[i].y);
  assert(a.targets[i].id == b.targets[i].id);
 }
 assert(!NU_BubbleHuntInit(&a, 10u, 480u, 9u, 1u));
 assert(!NU_BubbleHuntInit(&a, 640u, 480u, 11u, 1u));
 assert(NU_BubbleHuntInit(&a, 640u, 480u, 9u, 77u));
 for (i = 0u; i < 10u; ++i) {
  unsigned int j; int found = 0;
  memset(&event, 0, sizeof(event));
  for (j = 0u; j < NU_BUBBLE_HUNT_MAX_TARGETS; ++j) {
   NU_BubbleTarget *t = &a.targets[j];
   if (t->active) {
    assert(NU_BubbleHuntActivate(&a, t->x, t->y, &event));
    found = event.hit != 0u; break;
   }
  }
  assert(found);
  assert(event.xp_delta == 1u);
  if (i < 9u) assert(!event.wave_completed && !event.hp_restored);
 }
 assert(a.xp_earned == 10u);
 assert(a.wave_number == 2u);
 assert(a.hp == 10u);
 assert(event.wave_completed && event.hp_restored);
 assert(NU_BubbleHuntActivate(&a, -1, 0, &event) == 0);
 assert(NU_BubbleHuntTick(&a));
 puts("N.U Bubble Hunt native model tests passed");
 return 0;
}
