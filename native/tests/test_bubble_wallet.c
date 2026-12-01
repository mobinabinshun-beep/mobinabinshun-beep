#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../nu_bubble_wallet.h"
int main(void) {
 NU_BubbleWallet wallet,next,decoded,cap_wallet;
 NU_BubbleWalletEvent event;
 uint8_t bytes[NU_BUBBLE_WALLET_DISK_SIZE];
 size_t size; unsigned int i;
 assert(NU_BubbleWalletInit(&wallet,99u,1u,9u));
 assert(NU_BubbleWalletBeginWave(&wallet,&next,77u)); wallet=next;
 assert(NU_BubbleWalletRecordHit(&wallet,&next,77u,1u,&event));
 assert(wallet.xp==99u && wallet.wave_hits==0u);
 size=NU_BubbleWalletEncode(&next,bytes,sizeof(bytes));
 assert(size==NU_BUBBLE_WALLET_DISK_SIZE);
 assert(NU_BubbleWalletDecode(bytes,size,&decoded));
 assert(decoded.wave_active && decoded.wave_hits==1u && decoded.xp==100u);
 wallet=next;
 for(i=1u;i<10u;++i){
  assert(NU_BubbleWalletRecordHit(&wallet,&next,77u,i+1u,&event));
  wallet=next; assert(wallet.xp==100u+i); assert(wallet.wave_hits==i+1u);
 }
 assert(wallet.level==2u);
 assert(!NU_BubbleWalletRecordHit(&wallet,&next,77u,1u,&event));
 assert(NU_BubbleWalletCompleteWave(&wallet,&next,77u,&event)); wallet=next;
 assert(event.wave_completed&&event.wave_xp==10u&&event.hp_delta==1u);
 assert(wallet.hp==10u&&wallet.last_settled_wave_id==77u);
 assert(!NU_BubbleWalletCompleteWave(&wallet,&next,77u,&event));
 assert(!NU_BubbleWalletBeginWave(&wallet,&next,77u));
 size=NU_BubbleWalletEncode(&wallet,bytes,sizeof(bytes));
 assert(size==NU_BUBBLE_WALLET_DISK_SIZE);
 assert(NU_BubbleWalletDecode(bytes,size,&decoded));
 assert(decoded.xp==wallet.xp&&decoded.hp==wallet.hp);
 bytes[10]^=1u; assert(!NU_BubbleWalletDecode(bytes,size,&decoded)); bytes[10]^=1u;
 assert(NU_BubbleWalletInit(&cap_wallet,0u,1u,10u));
 assert(NU_BubbleWalletBeginWave(&cap_wallet,&next,78u)); cap_wallet=next;
 for(i=0u;i<10u;++i){assert(NU_BubbleWalletRecordHit(&cap_wallet,&next,78u,100u+i,&event));cap_wallet=next;}
 assert(NU_BubbleWalletCompleteWave(&cap_wallet,&next,78u,&event));
 assert(event.hp_delta==0u&&next.hp==10u);
 assert(NU_BubbleWalletInit(&cap_wallet,0u,1u,8u));
 assert(NU_BubbleWalletBeginWave(&cap_wallet,&next,79u)); cap_wallet=next;
 for(i=0u;i<3u;++i){assert(NU_BubbleWalletRecordHit(&cap_wallet,&next,79u,200u+i,&event));cap_wallet=next;}
 assert(NU_BubbleWalletSettleWave(&cap_wallet,&next,79u,&event));
 assert(!event.wave_completed && event.wave_hits==3u && event.hp_delta==0u);
 assert(next.hp==8u && next.xp==3u && next.last_settled_xp==3u);
 assert(!NU_BubbleWalletBeginWave(&next,&cap_wallet,79u));
 puts("N.U Bubble Wallet transaction model tests passed"); return 0;
}
