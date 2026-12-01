#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../nu_gen1_registry.h"

typedef union TestGameStorage {
 double align_double;
 void *align_pointer;
 uint8_t bytes[NU_G1_GAME_MAX_STATE_BYTES];
} TestGameStorage;

int main(void) {
 const NU_G1GameAdapter *adapter;
 NU_G1GameAdapter invalid;
 NU_Manifest manifest;
 uint8_t dummy_package[17];
 TestGameStorage storage;
 NU_G1GameSnapshot snapshot;
 NU_G1GameEvent event;
 unsigned int i,active;
 adapter=NU_G1FindGame("nu.gen1.bubble-hunt");
 assert(adapter!=NULL && NU_G1ValidateGameAdapter(adapter));
 assert(adapter->generation==1u && adapter->abi_major==NU_G1_GAME_ABI_MAJOR);
 assert(adapter->state_size<=sizeof(storage.bytes));
 assert(NU_G1FindGame("nu.gen1.mana-collector")==NULL);
 invalid=*adapter; invalid.abi_major=2u;
 assert(!NU_G1ValidateGameAdapter(&invalid));
 memset(&manifest,0,sizeof(manifest));
 strcpy(manifest.id,"nu.gen1.bubble-hunt");
 manifest.generation=1u;manifest.abi_major=1u;manifest.abi_minor=0u;
 manifest.package_size=17u;strcpy(manifest.key_id,"none");
 strcpy(manifest.signature,"unsigned");
 assert(NU_G1ResolveManifest(&manifest)==adapter);
 assert(!NU_ManifestVerify(&manifest,dummy_package,sizeof(dummy_package),NULL,NULL));
 manifest.abi_major=2u;assert(NU_G1ResolveManifest(&manifest)==NULL);
 assert(adapter->init(storage.bytes,640u,360u,9u,123u));
 assert(adapter->snapshot(storage.bytes,25u,9u,&snapshot));
 assert(snapshot.target_count==NU_G1_GAME_MAX_TARGETS);
 assert(snapshot.xp==25u && snapshot.hp==9u);
 for(i=0u;i<10u;++i) {
  unsigned int j; int found=0;
  assert(adapter->snapshot(storage.bytes,25u+i,9u,&snapshot));
  for(j=0u;j<snapshot.target_count;++j) {
   if(snapshot.targets[j].active) {
    uint32_t target_id=snapshot.targets[j].id;
    assert(adapter->activate(storage.bytes,snapshot.targets[j].x,
                             snapshot.targets[j].y,&event));
    assert(event.hit && event.target_id==target_id && event.xp_delta==1);
    found=1;
    break;
   }
  }
  assert(found);
 }
 assert(event.wave_completed);
 assert(adapter->snapshot(storage.bytes,35u,10u,&snapshot));
 active=0u;
 for(i=0u;i<snapshot.target_count;++i)if(snapshot.targets[i].active)++active;
 assert(active==0u);
 assert(adapter->tick(storage.bytes));
 puts("N.U Generation 1 adapter registry tests passed");
 return 0;
}
