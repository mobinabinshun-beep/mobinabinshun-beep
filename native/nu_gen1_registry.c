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

const NU_G1GameAdapter *NU_G1ResolveManifest(const NU_Manifest *manifest) {
 const NU_G1GameAdapter *adapter;
 if (!manifest || manifest->generation != 1u ||
     manifest->abi_major != NU_G1_GAME_ABI_MAJOR) return NULL;
 adapter=NU_G1FindGame(manifest->id);
 if (!adapter || adapter->generation != manifest->generation ||
     adapter->abi_major != manifest->abi_major ||
     manifest->abi_minor > adapter->abi_minor) return NULL;
 return adapter;
}
