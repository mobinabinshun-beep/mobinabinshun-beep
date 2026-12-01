#include "nu_gen1_game.h"
#include "nu_bubble_hunt.h"
#include <string.h>

static int bubble_adapter_init(void *state,uint16_t width,uint16_t height,
                               uint8_t hp,uint32_t seed) {
 return NU_BubbleHuntInit((NU_BubbleHunt *)state,width,height,hp,seed);
}
static int bubble_adapter_tick(void *state) {
 return NU_BubbleHuntTick((NU_BubbleHunt *)state);
}
static int bubble_adapter_activate(void *state,int32_t x,int32_t y,
                                   NU_G1GameEvent *out) {
 NU_BubbleEvent event;
 if (!out || !NU_BubbleHuntActivate((NU_BubbleHunt *)state,x,y,&event))
  return 0;
 memset(out,0,sizeof(*out));
 if (event.hit) {
  out->hit=1u; out->target_id=event.target_id;
  out->xp_delta=(int32_t)event.xp_delta;
 }
 out->wave_completed=event.wave_completed;
 return 1;
}
static int bubble_adapter_snapshot(const void *state,uint32_t xp,uint8_t hp,
                                   NU_G1GameSnapshot *out) {
 const NU_BubbleHunt *game=(const NU_BubbleHunt *)state;
 unsigned int i;
 if (!game || !out) return 0;
 memset(out,0,sizeof(*out));
 out->tick_count=game->tick_count; out->wave_number=game->wave_number;
 out->xp=xp; out->hp=hp;
 out->successful_hits=game->successful_hits;
 out->target_count=(uint8_t)NU_G1_GAME_MAX_TARGETS;
 for (i=0u;i<NU_G1_GAME_MAX_TARGETS;++i) {
  out->targets[i].x=game->targets[i].x;
  out->targets[i].y=game->targets[i].y;
  out->targets[i].radius=game->targets[i].radius;
  out->targets[i].id=game->targets[i].id;
  out->targets[i].active=game->targets[i].active;
 }
 return 1;
}
const NU_G1GameAdapter NU_BubbleHuntAdapter = {
 "nu.gen1.bubble-hunt",1u,NU_G1_GAME_ABI_MAJOR,0u,0u,
 sizeof(NU_BubbleHunt),bubble_adapter_init,bubble_adapter_tick,
 bubble_adapter_activate,bubble_adapter_snapshot
};
int NU_G1ValidateGameAdapter(const NU_G1GameAdapter *adapter) {
 if (!adapter || !adapter->game_id || !adapter->game_id[0] ||
     adapter->generation!=1u || adapter->abi_major!=NU_G1_GAME_ABI_MAJOR ||
     adapter->state_size==0u || adapter->state_size>NU_G1_GAME_MAX_STATE_BYTES ||
     !adapter->init || !adapter->tick || !adapter->activate ||
     !adapter->snapshot) return 0;
 return 1;
}
