#include "nu_bubble_wallet.h"
#include "nu_runtime.h"
#include <string.h>
#include <time.h>

#define NU_WALLET_V2_SETTLED_OFFSET 88u
#define NU_WALLET_V2_TX_OFFSET 2088u
#define NU_WALLET_V2_CRC_OFFSET 3068u
#define NU_WALLET_V2_TX_SIZE 24u

static void wallet_put16(uint8_t *p,uint16_t v) {
 p[0]=(uint8_t)v; p[1]=(uint8_t)(v>>8);
}
static uint16_t wallet_read16(const uint8_t *p) {
 return (uint16_t)((uint16_t)p[0]|((uint16_t)p[1]<<8));
}
static void wallet_put32(uint8_t *p,uint32_t v) {
 p[0]=(uint8_t)v; p[1]=(uint8_t)(v>>8);
 p[2]=(uint8_t)(v>>16); p[3]=(uint8_t)(v>>24);
}
static uint32_t wallet_read32(const uint8_t *p) {
 return (uint32_t)p[0]|((uint32_t)p[1]<<8)|
        ((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);
}
static int wallet_is_settled_id(const NU_BubbleWallet *w,uint32_t wave_id) {
 unsigned int i;
 for(i=0u;i<w->settled_count;++i)
  if(w->settled_wave_ids[i]==wave_id)return 1;
 return 0;
}
static int wallet_has_transaction(const NU_BubbleWallet *w,uint32_t wave_id,
                                  uint8_t asset,uint8_t category) {
 unsigned int i;
 for(i=0u;i<w->transaction_count;++i) {
  const NU_BubbleWalletTransaction *tx=&w->transactions[i];
  if(tx->wave_id==wave_id && tx->asset==asset && tx->category==category)
   return 1;
 }
 return 0;
}
int NU_BubbleWalletHasSettledWave(const NU_BubbleWallet *w,uint32_t wave_id) {
 unsigned int i;
 if(!w||!wave_id||w->settled_count>NU_BUBBLE_WALLET_MAX_SETTLED_WAVES||
    w->transaction_count>NU_BUBBLE_WALLET_MAX_TRANSACTIONS)return 0;
 for(i=0u;i<w->settled_count;++i)
  if(w->settled_wave_ids[i]==wave_id)return 1;
 for(i=0u;i<w->transaction_count;++i)
  if(w->transactions[i].wave_id==wave_id)return 1;
 return 0;
}
static int wallet_valid(const NU_BubbleWallet *w) {
 unsigned int i,j;
 if(!w||!w->level||!w->next_wave_id||!w->next_transaction_sequence||
    w->hp>NU_BUBBLE_WALLET_MAX_HP||w->wave_active>1u||
    w->wave_hits>NU_BUBBLE_WALLET_MAX_TARGETS||w->wave_hp_delta>1u||
    w->last_settled_hp_delta>1u||
    w->settled_count>NU_BUBBLE_WALLET_MAX_SETTLED_WAVES||
    w->transaction_count>NU_BUBBLE_WALLET_MAX_TRANSACTIONS)return 0;
 if(w->wave_active) {
  if(!w->wave_id||w->wave_xp!=(uint32_t)w->wave_hits||
     w->wave_hp_delta||NU_BubbleWalletHasSettledWave(w,w->wave_id))return 0;
 } else if(w->wave_hits||w->wave_xp||w->wave_hp_delta||w->wave_id) return 0;
 for(i=0u;i<NU_BUBBLE_WALLET_MAX_TARGETS;++i) {
  if(w->consumed_target_ids[i]) {
   if(!w->wave_active||i>=w->wave_hits)return 0;
   for(j=0u;j<i;++j)
    if(w->consumed_target_ids[j]==w->consumed_target_ids[i])return 0;
  }
 }
 for(i=0u;i<w->settled_count;++i) {
  if(!w->settled_wave_ids[i])return 0;
  for(j=0u;j<i;++j)
   if(w->settled_wave_ids[j]==w->settled_wave_ids[i])return 0;
 }
 for(i=w->settled_count;i<NU_BUBBLE_WALLET_MAX_SETTLED_WAVES;++i)
  if(w->settled_wave_ids[i])return 0;
 if(w->settled_count) {
  if(w->last_settled_wave_id!=w->settled_wave_ids[w->settled_count-1u])return 0;
 } else if(w->last_settled_wave_id) return 0;
 for(i=0u;i<w->transaction_count;++i) {
  const NU_BubbleWalletTransaction *tx=&w->transactions[i];
  if(!tx->wave_id||!tx->amount||!tx->sequence||
     (tx->asset!=NU_BUBBLE_WALLET_ASSET_XP &&
      tx->asset!=NU_BUBBLE_WALLET_ASSET_HP) ||
     !wallet_is_settled_id(w,tx->wave_id))return 0;
  if(tx->asset==NU_BUBBLE_WALLET_ASSET_XP) {
   if(tx->category!=NU_BUBBLE_WALLET_CATEGORY_GAME_REWARD ||
      tx->amount<1 || tx->amount>10 ||
      tx->successful_interactions==0u || tx->successful_interactions>10u)
    return 0;
  } else if(tx->category!=NU_BUBBLE_WALLET_CATEGORY_WAVE_HP_COMPLETION ||
            tx->amount!=1 || tx->successful_interactions!=10u)return 0;
  if(i && tx->sequence<=w->transactions[i-1u].sequence)return 0;
  for(j=0u;j<i;++j)
   if(w->transactions[j].wave_id==tx->wave_id &&
      w->transactions[j].asset==tx->asset &&
      w->transactions[j].category==tx->category)return 0;
 }
 for(i=w->transaction_count;i<NU_BUBBLE_WALLET_MAX_TRANSACTIONS;++i) {
  const NU_BubbleWalletTransaction *tx=&w->transactions[i];
  if(tx->wave_id||tx->amount||tx->resulting_balance||tx->sequence||
     tx->successful_interactions||tx->asset||tx->category||tx->timestamp_utc)return 0;
 }
 if(w->transaction_count &&
    w->next_transaction_sequence<=w->transactions[w->transaction_count-1u].sequence)
  return 0;
 if(NU_BubbleWalletHasSettledWave(w,w->next_wave_id))return 0;
 return 1;
}
static void wallet_add_transaction(NU_BubbleWallet *w,uint32_t wave_id,
                                   int32_t amount,uint32_t balance,
                                   uint16_t interactions,uint8_t asset,
                                   uint8_t category) {
 unsigned int i; time_t now;
 NU_BubbleWalletTransaction *tx;
 if(w->transaction_count>=NU_BUBBLE_WALLET_MAX_TRANSACTIONS) {
  for(i=1u;i<NU_BUBBLE_WALLET_MAX_TRANSACTIONS;++i)
   w->transactions[i-1u]=w->transactions[i];
  w->transaction_count=(uint8_t)(NU_BUBBLE_WALLET_MAX_TRANSACTIONS-1u);
 }
 tx=&w->transactions[w->transaction_count++];
 memset(tx,0,sizeof(*tx));
 tx->wave_id=wave_id;tx->amount=amount;tx->resulting_balance=balance;
 tx->sequence=w->next_transaction_sequence++;
 now=time(NULL);tx->timestamp_utc=now<(time_t)0?0u:(uint32_t)now;
 if(!w->next_transaction_sequence)w->next_transaction_sequence=1u;
 tx->successful_interactions=interactions;tx->asset=asset;tx->category=category;
}
static void wallet_add_settled_wave(NU_BubbleWallet *w,uint32_t wave_id) {
 unsigned int i;
 if(w->settled_count>=NU_BUBBLE_WALLET_MAX_SETTLED_WAVES) {
  for(i=1u;i<NU_BUBBLE_WALLET_MAX_SETTLED_WAVES;++i)
   w->settled_wave_ids[i-1u]=w->settled_wave_ids[i];
  w->settled_count=(uint16_t)(NU_BUBBLE_WALLET_MAX_SETTLED_WAVES-1u);
 }
 w->settled_wave_ids[w->settled_count++]=wave_id;
}
int NU_BubbleWalletInit(NU_BubbleWallet *w,uint32_t xp,uint32_t level,
                        uint8_t hp) {
 if(!w||!level||hp>NU_BUBBLE_WALLET_MAX_HP)return 0;
 memset(w,0,sizeof(*w));w->xp=xp;w->level=level;w->hp=hp;
 w->next_wave_id=1u;w->next_transaction_sequence=1u;
 return 1;
}
int NU_BubbleWalletBeginWave(const NU_BubbleWallet *current,
                             NU_BubbleWallet *next,uint32_t wave_id) {
 if(!wallet_valid(current)||!next||!wave_id||current->wave_active||
    wave_id!=current->next_wave_id ||
    NU_BubbleWalletHasSettledWave(current,wave_id))return 0;
 *next=*current;next->wave_id=wave_id;next->wave_active=1u;
 next->wave_hits=0u;next->wave_xp=0u;next->wave_hp_delta=0u;
 next->next_wave_id=wave_id+1u;
 if(!next->next_wave_id)next->next_wave_id=1u;
 memset(next->consumed_target_ids,0,sizeof(next->consumed_target_ids));
 return wallet_valid(next);
}
int NU_BubbleWalletRecordHit(const NU_BubbleWallet *current,
                             NU_BubbleWallet *next,uint32_t wave_id,
                             uint32_t target_id,NU_BubbleWalletEvent *event) {
 unsigned int i;uint32_t before_level,after_level;
 if(!wallet_valid(current)||!next||!event||!target_id||
    !current->wave_active||current->wave_id!=wave_id||
    current->wave_hits>=NU_BUBBLE_WALLET_MAX_TARGETS||
    current->xp==0xFFFFFFFFu)return 0;
 for(i=0u;i<current->wave_hits;++i)
  if(current->consumed_target_ids[i]==target_id)return 0;
 *next=*current;before_level=next->xp/100u;
 ++next->xp;++next->wave_xp;++next->wave_hits;
 after_level=next->xp/100u;
 if(after_level>before_level) {
  if(next->level>0xFFFFFFFFu-(after_level-before_level))return 0;
  next->level+=after_level-before_level;
 }
 next->consumed_target_ids[next->wave_hits-1u]=target_id;
 memset(event,0,sizeof(*event));event->xp_delta=1u;
 event->wave_xp=next->wave_xp;event->wave_id=wave_id;
 event->wave_hits=next->wave_hits;
 return wallet_valid(next);
}
int NU_BubbleWalletSettleWave(const NU_BubbleWallet *current,
                              NU_BubbleWallet *next,uint32_t wave_id,
                              NU_BubbleWalletEvent *event) {
 uint8_t completed;
 if(!wallet_valid(current)||!next||!event||!current->wave_active||
    current->wave_id!=wave_id||
    NU_BubbleWalletHasSettledWave(current,wave_id))return 0;
 completed=current->wave_hits==NU_BUBBLE_WALLET_MAX_TARGETS?1u:0u;
 *next=*current;
 next->last_settled_wave_id=wave_id;
 next->last_settled_xp=current->wave_xp;
 next->last_settled_hp_delta=0u;
 if(current->wave_xp>0u) {
  if(wallet_has_transaction(next,wave_id,NU_BUBBLE_WALLET_ASSET_XP,
                            NU_BUBBLE_WALLET_CATEGORY_GAME_REWARD))return 0;
  wallet_add_transaction(next,wave_id,(int32_t)current->wave_xp,next->xp,
                         current->wave_hits,NU_BUBBLE_WALLET_ASSET_XP,
                         NU_BUBBLE_WALLET_CATEGORY_GAME_REWARD);
 }
 if(completed && next->hp<NU_BUBBLE_WALLET_MAX_HP) {
  ++next->hp;next->last_settled_hp_delta=1u;
  wallet_add_transaction(next,wave_id,1,(uint32_t)next->hp,10u,
                         NU_BUBBLE_WALLET_ASSET_HP,
                         NU_BUBBLE_WALLET_CATEGORY_WAVE_COMPLETION_REWARD);
 }
 wallet_add_settled_wave(next,wave_id);
 next->wave_id=0u;next->wave_active=0u;next->wave_hits=0u;
 next->wave_xp=0u;next->wave_hp_delta=0u;
 memset(next->consumed_target_ids,0,sizeof(next->consumed_target_ids));
 memset(event,0,sizeof(*event));event->wave_id=wave_id;
 event->wave_xp=next->last_settled_xp;
 event->hp_delta=next->last_settled_hp_delta;
 event->wave_completed=completed;
 event->wave_hits=completed?10u:current->wave_hits;
 return wallet_valid(next);
}
int NU_BubbleWalletCompleteWave(const NU_BubbleWallet *current,
                                NU_BubbleWallet *next,uint32_t wave_id,
                                NU_BubbleWalletEvent *event) {
 if(!current||current->wave_hits!=NU_BUBBLE_WALLET_MAX_TARGETS)return 0;
 return NU_BubbleWalletSettleWave(current,next,wave_id,event);
}
size_t NU_BubbleWalletEncode(const NU_BubbleWallet *w,uint8_t *out,
                             size_t capacity) {
 size_t i;uint8_t *tx;
 if(!wallet_valid(w)||!out||capacity<NU_BUBBLE_WALLET_DISK_SIZE)return 0u;
 memset(out,0,NU_BUBBLE_WALLET_DISK_SIZE);
 out[0]='N';out[1]='U';out[2]='W';out[3]='B';out[4]=2u;
 out[6]=w->wave_hits;out[7]=w->hp;
 wallet_put32(out+8u,w->xp);wallet_put32(out+12u,w->level);
 out[16]=w->wave_active;out[17]=w->wave_hp_delta;
 out[18]=w->last_settled_hp_delta;out[19]=w->transaction_count;
 wallet_put32(out+20u,w->wave_id);
 wallet_put32(out+24u,w->last_settled_wave_id);
 wallet_put32(out+28u,w->wave_xp);
 wallet_put32(out+32u,w->last_settled_xp);
 wallet_put32(out+36u,w->next_wave_id);
 wallet_put32(out+40u,w->next_transaction_sequence);
 wallet_put16(out+44u,w->settled_count);
 for(i=0u;i<NU_BUBBLE_WALLET_MAX_TARGETS;++i)
  wallet_put32(out+48u+i*4u,w->consumed_target_ids[i]);
 for(i=0u;i<w->settled_count;++i)
  wallet_put32(out+NU_WALLET_V2_SETTLED_OFFSET+i*4u,w->settled_wave_ids[i]);
 for(i=0u;i<w->transaction_count;++i) {
  const NU_BubbleWalletTransaction *item=&w->transactions[i];
  tx=out+NU_WALLET_V2_TX_OFFSET+i*NU_WALLET_V2_TX_SIZE;
  wallet_put32(tx,item->wave_id);wallet_put32(tx+4u,(uint32_t)item->amount);
  wallet_put32(tx+8u,item->resulting_balance);wallet_put32(tx+12u,item->sequence);
  wallet_put16(tx+16u,item->successful_interactions);
  tx[18]=item->asset;tx[19]=item->category;
  wallet_put32(tx+20u,item->timestamp_utc);
 }
 wallet_put32(out+NU_WALLET_V2_CRC_OFFSET,NU_CRC32(out,NU_WALLET_V2_CRC_OFFSET));
 return NU_BUBBLE_WALLET_DISK_SIZE;
}
static int wallet_decode_v1(const uint8_t *data,NU_BubbleWallet *w) {
 size_t i;uint32_t max_id;
 if(data[4]!=1u||data[5]!=0u||data[6]!=0u||data[7]!=0u||
    data[37]!=0u||data[38]!=0u||data[39]!=0u||
    wallet_read32(data+80u)!=NU_CRC32(data,80u))return 0;
 memset(w,0,sizeof(*w));
 w->xp=wallet_read32(data+8u);w->level=wallet_read32(data+12u);
 w->hp=data[16];w->wave_active=data[17];w->wave_hits=data[18];
 w->wave_hp_delta=data[19];w->wave_id=wallet_read32(data+20u);
 w->last_settled_wave_id=wallet_read32(data+24u);
 w->wave_xp=wallet_read32(data+28u);w->last_settled_xp=wallet_read32(data+32u);
 w->last_settled_hp_delta=data[36];
 for(i=0u;i<NU_BUBBLE_WALLET_MAX_TARGETS;++i)
  w->consumed_target_ids[i]=wallet_read32(data+40u+i*4u);
 max_id=w->wave_id>w->last_settled_wave_id?w->wave_id:w->last_settled_wave_id;
 w->next_wave_id=max_id+1u;if(!w->next_wave_id)w->next_wave_id=1u;
 w->next_transaction_sequence=1u;
 if(w->last_settled_wave_id) {
  w->settled_wave_ids[0]=w->last_settled_wave_id;w->settled_count=1u;
 }
 return wallet_valid(w);
}
int NU_BubbleWalletDecode(const uint8_t *data,size_t size,
                          NU_BubbleWallet *wallet) {
 NU_BubbleWallet parsed;size_t i;const uint8_t *tx;
 if(!data||!wallet||size<8u||data[0]!='N'||data[1]!='U'||
    data[2]!='W'||data[3]!='B')return 0;
 if(size==NU_BUBBLE_WALLET_DISK_SIZE_V1) {
  if(!wallet_decode_v1(data,&parsed))return 0;
  *wallet=parsed;return 1;
 }
 if(size!=NU_BUBBLE_WALLET_DISK_SIZE||data[4]!=2u||
    data[5]!=0u||data[46]!=0u||data[47]!=0u||
    wallet_read32(data+NU_WALLET_V2_CRC_OFFSET)!=
     NU_CRC32(data,NU_WALLET_V2_CRC_OFFSET))return 0;
 memset(&parsed,0,sizeof(parsed));
 parsed.wave_hits=data[6];parsed.hp=data[7];
 parsed.xp=wallet_read32(data+8u);parsed.level=wallet_read32(data+12u);
 parsed.wave_active=data[16];parsed.wave_hp_delta=data[17];
 parsed.last_settled_hp_delta=data[18];parsed.transaction_count=data[19];
 parsed.wave_id=wallet_read32(data+20u);
 parsed.last_settled_wave_id=wallet_read32(data+24u);
 parsed.wave_xp=wallet_read32(data+28u);
 parsed.last_settled_xp=wallet_read32(data+32u);
 parsed.next_wave_id=wallet_read32(data+36u);
 parsed.next_transaction_sequence=wallet_read32(data+40u);
 parsed.settled_count=wallet_read16(data+44u);
 if(parsed.settled_count>NU_BUBBLE_WALLET_MAX_SETTLED_WAVES||
    parsed.transaction_count>NU_BUBBLE_WALLET_MAX_TRANSACTIONS)return 0;
 for(i=0u;i<NU_BUBBLE_WALLET_MAX_TARGETS;++i)
  parsed.consumed_target_ids[i]=wallet_read32(data+48u+i*4u);
 for(i=0u;i<parsed.settled_count;++i)
  parsed.settled_wave_ids[i]=wallet_read32(data+NU_WALLET_V2_SETTLED_OFFSET+i*4u);
 for(i=parsed.settled_count;i<NU_BUBBLE_WALLET_MAX_SETTLED_WAVES;++i)
  if(wallet_read32(data+NU_WALLET_V2_SETTLED_OFFSET+i*4u))return 0;
 for(i=parsed.transaction_count;i<NU_BUBBLE_WALLET_MAX_TRANSACTIONS;++i) {
  size_t j;tx=data+NU_WALLET_V2_TX_OFFSET+i*NU_WALLET_V2_TX_SIZE;
  for(j=0u;j<NU_WALLET_V2_TX_SIZE;++j)if(tx[j])return 0;
 }
 for(i=0u;i<parsed.transaction_count;++i) {
  NU_BubbleWalletTransaction *item=&parsed.transactions[i];
  tx=data+NU_WALLET_V2_TX_OFFSET+i*NU_WALLET_V2_TX_SIZE;
  item->wave_id=wallet_read32(tx);item->amount=(int32_t)wallet_read32(tx+4u);
  item->resulting_balance=wallet_read32(tx+8u);item->sequence=wallet_read32(tx+12u);
  item->successful_interactions=wallet_read16(tx+16u);
  item->asset=tx[18];item->category=tx[19];
  item->timestamp_utc=wallet_read32(tx+20u);
 }
 for(i=2664u;i<NU_WALLET_V2_CRC_OFFSET;++i)if(data[i])return 0;
 if(!wallet_valid(&parsed))return 0;
 *wallet=parsed;return 1;
}
