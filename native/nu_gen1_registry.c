#include "nu_gen1_registry.h"
#include <string.h>
extern const NU_G1GameAdapter NU_BubbleHuntAdapter;
static const NU_G1GameAdapter *const nu_gen1_games[] = {
 &NU_BubbleHuntAdapter
};
const NU_G1GameAdapter *NU_G1FindGame(const char *game_id) {
 size_t i;
 if (!game_id || !game_id[0]) return NULL;
 for (i=0u;i<sizeof(nu_gen1_games)/sizeof(nu_gen1_games[0]);++i) {
  const NU_G1GameAdapter *adapter=nu_gen1_games[i];
  if (NU_G1ValidateGameAdapter(adapter) &&
      strcmp(adapter->game_id,game_id)==0) return adapter;
 }
 return NULL;
}
