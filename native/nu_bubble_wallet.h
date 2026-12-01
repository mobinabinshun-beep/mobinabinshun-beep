#ifndef NU_BUBBLE_WALLET_H
#define NU_BUBBLE_WALLET_H
#include <stddef.h>
#include <stdint.h>
#define NU_BUBBLE_WALLET_DISK_SIZE 84u
#define NU_BUBBLE_WALLET_MAX_TARGETS 10u
#define NU_BUBBLE_WALLET_MAX_HP 10u
typedef struct NU_BubbleWallet {
 uint32_t xp, level, wave_id, last_settled_wave_id;
 uint32_t wave_xp, last_settled_xp;
 uint32_t consumed_target_ids[NU_BUBBLE_WALLET_MAX_TARGETS];
 uint8_t hp, wave_active, wave_hits, wave_hp_delta;
 uint8_t last_settled_hp_delta;
} NU_BubbleWallet;
typedef struct NU_BubbleWalletEvent {
 uint32_t xp_delta, wave_xp, wave_id;
 uint8_t hp_delta, wave_hits, wave_completed;
} NU_BubbleWalletEvent;
int NU_BubbleWalletInit(NU_BubbleWallet *wallet, uint32_t xp,
                        uint32_t level, uint8_t hp);
/* All mutations are two-phase: write next to durable storage before committing it. */
int NU_BubbleWalletBeginWave(const NU_BubbleWallet *current,
                             NU_BubbleWallet *next, uint32_t wave_id);
int NU_BubbleWalletRecordHit(const NU_BubbleWallet *current,
                             NU_BubbleWallet *next, uint32_t wave_id,
                             uint32_t target_id, NU_BubbleWalletEvent *event);
int NU_BubbleWalletSettleWave(const NU_BubbleWallet *current,
                             NU_BubbleWallet *next, uint32_t wave_id,
                             NU_BubbleWalletEvent *event);
int NU_BubbleWalletCompleteWave(const NU_BubbleWallet *current,
                                NU_BubbleWallet *next, uint32_t wave_id,
                                NU_BubbleWalletEvent *event);
size_t NU_BubbleWalletEncode(const NU_BubbleWallet *wallet,
                             uint8_t *output, size_t capacity);
int NU_BubbleWalletDecode(const uint8_t *data, size_t size,
                          NU_BubbleWallet *wallet);
#endif
