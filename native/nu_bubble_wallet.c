#include "nu_bubble_wallet.h"
#include "nu_runtime.h"
#include <string.h>

static void wallet_put32(uint8_t *p, uint32_t v) {
 p[0]=(uint8_t)v; p[1]=(uint8_t)(v>>8);
 p[2]=(uint8_t)(v>>16); p[3]=(uint8_t)(v>>24);
}
static uint32_t wallet_read32(const uint8_t *p) {
 return (uint32_t)p[0] | ((uint32_t)p[1]<<8) |
        ((uint32_t)p[2]<<16) | ((uint32_t)p[3]<<24);
}
static int wallet_valid(const NU_BubbleWallet *w) {
 unsigned int i;
 if (!w || w->level == 0u || w->hp > NU_BUBBLE_WALLET_MAX_HP ||
     w->wave_active > 1u || w->wave_hits > NU_BUBBLE_WALLET_MAX_TARGETS ||
     w->wave_hp_delta > 1u || w->last_settled_hp_delta > 1u) return 0;
 if (w->wave_active) {
  if (!w->wave_id || w->wave_id == w->last_settled_wave_id ||
      w->wave_xp != (uint32_t)w->wave_hits || w->wave_hits > 10u || w->wave_hp_delta != 0u) return 0;
 } else if (w->wave_hits || w->wave_xp || w->wave_hp_delta || w->wave_id) return 0;
 for (i=0u; i<NU_BUBBLE_WALLET_MAX_TARGETS; ++i) {
  unsigned int j;
  if (!w->consumed_target_ids[i]) continue;
  if (!w->wave_active || i >= w->wave_hits) return 0;
  for (j=0u; j<i; ++j)
   if (w->consumed_target_ids[j] == w->consumed_target_ids[i]) return 0;
 }
 return 1;
}
int NU_BubbleWalletInit(NU_BubbleWallet *w, uint32_t xp,
                        uint32_t level, uint8_t hp) {
 if (!w || !level || hp > NU_BUBBLE_WALLET_MAX_HP) return 0;
 memset(w,0,sizeof(*w)); w->xp=xp; w->level=level; w->hp=hp; return 1;
}
int NU_BubbleWalletBeginWave(const NU_BubbleWallet *current,
                             NU_BubbleWallet *next, uint32_t wave_id) {
 if (!wallet_valid(current) || !next || !wave_id || current->wave_active ||
     wave_id == current->last_settled_wave_id) return 0;
 *next=*current; next->wave_id=wave_id; next->wave_active=1u;
 next->wave_hits=0u; next->wave_xp=0u; next->wave_hp_delta=0u;
 memset(next->consumed_target_ids,0,sizeof(next->consumed_target_ids));
 return 1;
}
int NU_BubbleWalletRecordHit(const NU_BubbleWallet *current,
                             NU_BubbleWallet *next, uint32_t wave_id,
                             uint32_t target_id, NU_BubbleWalletEvent *event) {
 unsigned int i;
 uint32_t before_level, after_level;
 if (!wallet_valid(current) || !next || !event || !target_id ||
     !current->wave_active || current->wave_id != wave_id ||
     current->wave_hits >= 10u || current->xp == 0xFFFFFFFFu) return 0;
 for (i=0u; i<current->wave_hits; ++i)
  if (current->consumed_target_ids[i] == target_id) return 0;
 *next=*current; before_level=next->xp/100u;
 ++next->xp; ++next->wave_xp; ++next->wave_hits;
 after_level=next->xp/100u;
 if (after_level > before_level) {
  if (next->level > 0xFFFFFFFFu-(after_level-before_level)) return 0;
  next->level += after_level-before_level;
 }
 next->consumed_target_ids[next->wave_hits-1u]=target_id;
 memset(event,0,sizeof(*event)); event->xp_delta=1u;
 event->wave_xp=next->wave_xp; event->wave_id=wave_id;
 event->wave_hits=next->wave_hits;
 return wallet_valid(next);
}
int NU_BubbleWalletSettleWave(const NU_BubbleWallet *current,
                             NU_BubbleWallet *next, uint32_t wave_id,
                             NU_BubbleWalletEvent *event) {
 uint8_t completed;
 if (!wallet_valid(current) || !next || !event || !current->wave_active ||
     current->wave_id != wave_id) return 0;
 completed = current->wave_hits == 10u ? 1u : 0u;
 *next=*current;
 next->last_settled_wave_id=wave_id;
 next->last_settled_xp=current->wave_xp;
 next->last_settled_hp_delta=0u;
 if (completed && next->hp < NU_BUBBLE_WALLET_MAX_HP) {
  ++next->hp; next->last_settled_hp_delta=1u;
 }
 next->wave_id=0u; next->wave_active=0u; next->wave_hits=0u;
 next->wave_xp=0u; next->wave_hp_delta=0u;
 memset(next->consumed_target_ids,0,sizeof(next->consumed_target_ids));
 memset(event,0,sizeof(*event)); event->wave_id=wave_id;
 event->wave_xp=next->last_settled_xp;
 event->hp_delta=next->last_settled_hp_delta;
 event->wave_completed=completed;
 event->wave_hits=completed ? 10u : current->wave_hits;
 return wallet_valid(next);
}
int NU_BubbleWalletCompleteWave(const NU_BubbleWallet *current,
                                NU_BubbleWallet *next, uint32_t wave_id,
                                NU_BubbleWalletEvent *event) {
 if (!current || current->wave_hits != 10u) return 0;
 return NU_BubbleWalletSettleWave(current,next,wave_id,event);
}
size_t NU_BubbleWalletEncode(const NU_BubbleWallet *w,
                             uint8_t *out, size_t capacity) {
 size_t i;
 if (!wallet_valid(w) || !out || capacity < NU_BUBBLE_WALLET_DISK_SIZE)
  return 0u;
 memset(out,0,NU_BUBBLE_WALLET_DISK_SIZE);
 out[0]='N'; out[1]='U'; out[2]='W'; out[3]='B';
 out[4]=1u; out[5]=0u;
 wallet_put32(out+8u,w->xp); wallet_put32(out+12u,w->level);
 out[16]=w->hp; out[17]=w->wave_active; out[18]=w->wave_hits;
 out[19]=w->wave_hp_delta;
 wallet_put32(out+20u,w->wave_id);
 wallet_put32(out+24u,w->last_settled_wave_id);
 wallet_put32(out+28u,w->wave_xp);
 wallet_put32(out+32u,w->last_settled_xp);
 out[36]=w->last_settled_hp_delta;
 for (i=0u; i<NU_BUBBLE_WALLET_MAX_TARGETS; ++i)
  wallet_put32(out+40u+i*4u,w->consumed_target_ids[i]);
 wallet_put32(out+80u,NU_CRC32(out,80u));
 return NU_BUBBLE_WALLET_DISK_SIZE;
}
int NU_BubbleWalletDecode(const uint8_t *data, size_t size,
                          NU_BubbleWallet *wallet) {
 NU_BubbleWallet parsed; size_t i;
 if (!data || !wallet || size != NU_BUBBLE_WALLET_DISK_SIZE ||
     data[0]!='N' || data[1]!='U' || data[2]!='W' || data[3]!='B' ||
     data[4]!=1u || data[5]!=0u || data[6]!=0u || data[7]!=0u ||
     data[37]!=0u || data[38]!=0u || data[39]!=0u ||
     wallet_read32(data+80u)!=NU_CRC32(data,80u)) return 0;
 memset(&parsed,0,sizeof(parsed));
 parsed.xp=wallet_read32(data+8u); parsed.level=wallet_read32(data+12u);
 parsed.hp=data[16]; parsed.wave_active=data[17]; parsed.wave_hits=data[18];
 parsed.wave_hp_delta=data[19]; parsed.wave_id=wallet_read32(data+20u);
 parsed.last_settled_wave_id=wallet_read32(data+24u);
 parsed.wave_xp=wallet_read32(data+28u);
 parsed.last_settled_xp=wallet_read32(data+32u);
 parsed.last_settled_hp_delta=data[36];
 for (i=0u; i<NU_BUBBLE_WALLET_MAX_TARGETS; ++i)
  parsed.consumed_target_ids[i]=wallet_read32(data+40u+i*4u);
 if (!wallet_valid(&parsed)) return 0;
 *wallet=parsed; return 1;
}
