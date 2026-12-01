#ifndef NU_GEN1_GAME_H
#define NU_GEN1_GAME_H
#include <stddef.h>
#include <stdint.h>
#define NU_G1_GAME_ABI_MAJOR 1u
#define NU_G1_GAME_MAX_STATE_BYTES 1024u
#define NU_G1_GAME_MAX_TARGETS 10u
typedef struct NU_G1RenderTarget {
 int32_t x, y, radius;
 uint32_t id;
 uint8_t active;
} NU_G1RenderTarget;
typedef struct NU_G1GameSnapshot {
 uint32_t tick_count, wave_number, xp;
 uint8_t hp, successful_hits, target_count;
 NU_G1RenderTarget targets[NU_G1_GAME_MAX_TARGETS];
} NU_G1GameSnapshot;
typedef struct NU_G1GameEvent {
 uint32_t target_id;
 int32_t xp_delta;
 uint8_t hit, wave_completed;
} NU_G1GameEvent;
typedef struct NU_G1GameAdapter {
 const char *game_id;
 uint16_t generation, abi_major, abi_minor;
 uint32_t capability_flags;
 size_t state_size;
 int (*init)(void *, uint16_t, uint16_t, uint8_t, uint32_t);
 int (*tick)(void *);
 int (*activate)(void *, int32_t, int32_t, NU_G1GameEvent *);
 int (*snapshot)(const void *, uint32_t, uint8_t, NU_G1GameSnapshot *);
} NU_G1GameAdapter;
int NU_G1ValidateGameAdapter(const NU_G1GameAdapter *adapter);
#endif
