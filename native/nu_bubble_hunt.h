#ifndef NU_BUBBLE_HUNT_H
#define NU_BUBBLE_HUNT_H
#include <stdint.h>

#define NU_BUBBLE_HUNT_MAX_TARGETS 10u
#define NU_BUBBLE_HUNT_HITS_PER_WAVE 10u
#define NU_BUBBLE_HUNT_MAX_HP 10u

typedef struct NU_BubbleTarget {
 int32_t x, y, vx, vy, rem_x, rem_y, radius;
 uint32_t id;
 uint8_t active;
} NU_BubbleTarget;

typedef struct NU_BubbleHunt {
 uint32_t tick_count, next_target_id, wave_number, rng_state;
 uint16_t width, height;
 uint8_t successful_hits, hp;
 uint32_t xp_earned;
 NU_BubbleTarget targets[NU_BUBBLE_HUNT_MAX_TARGETS];
} NU_BubbleHunt;

typedef struct NU_BubbleEvent {
 uint8_t hit, wave_completed, hp_restored;
 uint32_t xp_delta, target_id;
} NU_BubbleEvent;

/* Deterministic native game model; rendering and OS input remain host services. */
int NU_BubbleHuntInit(NU_BubbleHunt *game, uint16_t width,
                      uint16_t height, uint8_t initial_hp, uint32_t seed);
/* Advance one simulation tick. Coordinates are integer logical pixels. */
int NU_BubbleHuntTick(NU_BubbleHunt *game);
/* Resolve a pointer/keyboard activation at logical coordinates. */
int NU_BubbleHuntActivate(NU_BubbleHunt *game, int32_t x, int32_t y,
                          NU_BubbleEvent *event);
#endif
