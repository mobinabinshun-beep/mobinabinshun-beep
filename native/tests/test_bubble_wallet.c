#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../nu_bubble_wallet.h"
#include "../nu_data_bundle.h"
int main(void) {
 NU_BubbleWallet wallet,next,decoded,cap_wallet;
 NU_BubbleWalletEvent event;
 uint8_t bytes[NU_BUBBLE_WALLET_DISK_SIZE],bundle[4096];
 NU_BundleEntry bundle_entry; NU_BundleView bundle_view;
 size_t size,bundle_size; unsigned int i;
 assert(NU_BubbleWalletInit(&wallet,99u,1u,9u));
 assert(NU_BubbleWalletBeginWave(&wallet,&next,1u)); wallet=next;
 assert(NU_BubbleWalletRecordHit(&wallet,&next,1u,1u,&event));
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
 assert(NU_BubbleWalletCompleteWave(&wallet,&next,1u,&event)); wallet=next;
 assert(event.wave_completed&&event.wave_xp==10u&&event.hp_delta==1u);
 assert(wallet.hp==10u&&wallet.last_settled_wave_id==1u);
 assert(wallet.transaction_count==2u && wallet.settled_count==1u);
 assert(wallet.transactions[0].asset==NU_BUBBLE_WALLET_ASSET_XP);
 assert(wallet.transactions[0].amount==10 && wallet.transactions[0].successful_interactions==10u);
 assert(wallet.transactions[1].asset==NU_BUBBLE_WALLET_ASSET_HP);
 assert(wallet.transactions[1].amount==1 && wallet.transactions[1].resulting_balance==10u);
 assert(NU_BubbleWalletHasSettledWave(&wallet,1u) && wallet.next_wave_id==2u);
 assert(!NU_BubbleWalletCompleteWave(&wallet,&next,77u,&event));
 assert(!NU_BubbleWalletBeginWave(&wallet,&next,1u));
 size=NU_BubbleWalletEncode(&wallet,bytes,sizeof(bytes));
 assert(size==NU_BUBBLE_WALLET_DISK_SIZE);
 assert(NU_BubbleWalletDecode(bytes,size,&decoded));
 assert(decoded.xp==wallet.xp&&decoded.hp==wallet.hp);
 assert(decoded.transaction_count==2u && decoded.settled_count==1u);
 memset(&bundle_entry,0,sizeof(bundle_entry));
 bundle_entry.data_class=NU_BUNDLE_WALLET;bundle_entry.schema_major=1u;
 strcpy(bundle_entry.id,"wallet.shared");bundle_entry.data=bytes;
 bundle_entry.size=(uint32_t)size;
 bundle_size=NU_BundleBuild(&bundle_entry,1u,bundle,sizeof(bundle));
 assert(bundle_size>NU_BUNDLE_HEADER_SIZE);
 assert(NU_BundleParse(bundle,bundle_size,&bundle_view));
 assert(bundle_view.count==1u && bundle_view.entries[0].data_class==NU_BUNDLE_WALLET);
 assert(NU_BubbleWalletDecode(bundle_view.entries[0].data,
                              bundle_view.entries[0].size,&decoded));
 bytes[10]^=1u; assert(!NU_BubbleWalletDecode(bytes,size,&decoded)); bytes[10]^=1u;
 assert(NU_BubbleWalletInit(&cap_wallet,0u,1u,10u));
 assert(NU_BubbleWalletBeginWave(&cap_wallet,&next,1u)); cap_wallet=next;
 for(i=0u;i<10u;++i){assert(NU_BubbleWalletRecordHit(&cap_wallet,&next,1u,100u+i,&event));cap_wallet=next;}
 assert(NU_BubbleWalletCompleteWave(&cap_wallet,&next,1u,&event));
 assert(event.hp_delta==0u&&next.hp==10u);
 assert(next.transaction_count==1u && next.transactions[0].asset==NU_BUBBLE_WALLET_ASSET_XP);
 assert(NU_BubbleWalletInit(&cap_wallet,0u,1u,8u));
 assert(NU_BubbleWalletBeginWave(&cap_wallet,&next,1u)); cap_wallet=next;
 for(i=0u;i<3u;++i){assert(NU_BubbleWalletRecordHit(&cap_wallet,&next,1u,200u+i,&event));cap_wallet=next;}
 assert(NU_BubbleWalletSettleWave(&cap_wallet,&next,1u,&event));
 assert(!event.wave_completed && event.wave_hits==3u && event.hp_delta==0u);
 assert(next.hp==8u && next.xp==3u && next.last_settled_xp==3u);
 assert(next.transaction_count==1u && next.transactions[0].amount==3);
 assert(next.transactions[0].successful_interactions==3u);
 assert(!NU_BubbleWalletBeginWave(&next,&cap_wallet,1u);
 puts("N.U Bubble Wallet transaction model tests passed"); return 0;
}
