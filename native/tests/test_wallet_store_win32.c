#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../nu_wallet_store.h"
#include "../nu_data_bundle.h"
#include "../nu_runtime.h"

int main(void) {
 char directory[MAX_PATH], temporary[MAX_PATH], path[MAX_PATH], migration_path[MAX_PATH];
 DWORD length, written, migration_size; HANDLE file, lock;
 uint8_t legacy_wallet[NU_BUBBLE_WALLET_DISK_SIZE_V1], bundle[4096];
 NU_BundleEntry bundle_entry; size_t bundle_size;
 NU_BubbleWallet wallet, next, loaded;
 NU_BubbleWalletEvent event;
 unsigned int i; uint8_t corrupt='X';
 length=GetTempPathA(MAX_PATH,directory);
 assert(length>0u && length<MAX_PATH);
 assert(GetTempFileNameA(directory,"NUW",0u,temporary)!=0u);
 assert(DeleteFileA(temporary));
 assert(CreateDirectoryA(temporary,NULL));
 lstrcpyA(path,temporary); lstrcatA(path,"\\profile.nudb");
 assert(NU_BubbleWalletInit(&wallet,49u,1u,8u));
 assert(NU_WalletStoreSave(path,&wallet));
 assert(NU_WalletStoreLoad(path,&loaded)==1);
 assert(loaded.xp==49u && loaded.hp==8u && loaded.level==1u);
 assert(NU_BubbleWalletBeginWave(&wallet,&next,1u)); wallet=next;
 for(i=0u;i<3u;++i) {
  assert(NU_BubbleWalletRecordHit(&wallet,&next,1u,10u+i,&event));
  assert(NU_WalletStoreSave(path,&next));
  wallet=next;
 }
 assert(NU_WalletStoreLoad(path,&loaded)==1);
 assert(loaded.wave_active && loaded.wave_hits==3u && loaded.xp==52u);
 lock=CreateFileA(path,GENERIC_READ,0u,NULL,OPEN_EXISTING,
                  FILE_ATTRIBUTE_NORMAL,NULL);
 assert(lock!=INVALID_HANDLE_VALUE);
 assert(NU_BubbleWalletRecordHit(&loaded,&next,1u,99u,&event));
 assert(!NU_WalletStoreSave(path,&next));
 assert(CloseHandle(lock));
 assert(NU_WalletStoreLoad(path,&loaded)==1);
 assert(loaded.xp==52u && loaded.wave_hits==3u);
 assert(NU_BubbleWalletSettleWave(&loaded,&next,1u,&event));
 assert(NU_WalletStoreSave(path,&next));
 assert(NU_WalletStoreLoad(path,&loaded)==1);
 assert(!loaded.wave_active && loaded.transaction_count==1u);
 assert(loaded.transactions[0].amount==3 && loaded.transactions[0].asset==NU_BUBBLE_WALLET_ASSET_XP);
 file=CreateFileA(path,GENERIC_WRITE,FILE_SHARE_READ,NULL,OPEN_EXISTING,
                  FILE_ATTRIBUTE_NORMAL,NULL);
 assert(file!=INVALID_HANDLE_VALUE);
 assert(SetFilePointer(file,0,NULL,FILE_BEGIN)!=INVALID_SET_FILE_POINTER);
 assert(WriteFile(file,&corrupt,1u,&written,NULL) && written==1u);
 assert(CloseHandle(file));
 assert(NU_WalletStoreLoad(path,&loaded)==-1);
 assert(NU_WalletStoreSave(path,&wallet));
 assert(NU_WalletStoreLoad(path,&loaded)==1);
 assert(loaded.xp==wallet.xp && loaded.wave_hits==wallet.wave_hits);
 lstrcpyA(migration_path,temporary);lstrcatA(migration_path,"\\legacy.nudb");
 ZeroMemory(legacy_wallet,sizeof(legacy_wallet));
 legacy_wallet[0]='N';legacy_wallet[1]='U';legacy_wallet[2]='W';legacy_wallet[3]='B';
 legacy_wallet[4]=1u;legacy_wallet[16]=7u;
 legacy_wallet[17]=0u;legacy_wallet[18]=0u;
 legacy_wallet[8]=123u;legacy_wallet[12]=1u;
 legacy_wallet[80]=(uint8_t)NU_CRC32(legacy_wallet,80u);
 legacy_wallet[81]=(uint8_t)(NU_CRC32(legacy_wallet,80u)>>8);
 legacy_wallet[82]=(uint8_t)(NU_CRC32(legacy_wallet,80u)>>16);
 legacy_wallet[83]=(uint8_t)(NU_CRC32(legacy_wallet,80u)>>24);
 ZeroMemory(&bundle_entry,sizeof(bundle_entry));
 bundle_entry.data_class=NU_BUNDLE_WALLET;bundle_entry.schema_major=1u;
 lstrcpyA(bundle_entry.id,"wallet.shared");bundle_entry.data=legacy_wallet;
 bundle_entry.size=NU_BUBBLE_WALLET_DISK_SIZE_V1;
 bundle_size=NU_BundleBuild(&bundle_entry,1u,bundle,sizeof(bundle));
 assert(bundle_size>0u);
 file=CreateFileA(migration_path,GENERIC_WRITE,0u,NULL,CREATE_ALWAYS,
                  FILE_ATTRIBUTE_NORMAL,NULL);
 assert(file!=INVALID_HANDLE_VALUE);
 assert(WriteFile(file,bundle,(DWORD)bundle_size,&written,NULL)&&written==(DWORD)bundle_size);
 assert(CloseHandle(file));
 assert(NU_WalletStoreLoad(migration_path,&loaded)==1);
 assert(loaded.xp==123u && loaded.hp==7u && loaded.next_wave_id==1u);
 file=CreateFileA(migration_path,GENERIC_READ,FILE_SHARE_READ,NULL,OPEN_EXISTING,
                  FILE_ATTRIBUTE_NORMAL,NULL);
 assert(file!=INVALID_HANDLE_VALUE);
 migration_size=GetFileSize(file,NULL);assert(migration_size>1000u);
 assert(CloseHandle(file));
 assert(DeleteFileA(migration_path));
 assert(DeleteFileA(path));
 assert(RemoveDirectoryA(temporary));
 puts("N.U Win32 Wallet store atomicity and recovery tests passed");
 return 0;
}
