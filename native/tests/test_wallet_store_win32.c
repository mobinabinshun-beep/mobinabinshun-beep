#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../nu_wallet_store.h"

int main(void) {
 char directory[MAX_PATH], temporary[MAX_PATH], path[MAX_PATH];
 DWORD length, written; HANDLE file, lock;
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
 assert(NU_BubbleWalletBeginWave(&wallet,&next,900u)); wallet=next;
 for(i=0u;i<3u;++i) {
  assert(NU_BubbleWalletRecordHit(&wallet,&next,900u,10u+i,&event));
  assert(NU_WalletStoreSave(path,&next));
  wallet=next;
 }
 assert(NU_WalletStoreLoad(path,&loaded)==1);
 assert(loaded.wave_active && loaded.wave_hits==3u && loaded.xp==52u);
 lock=CreateFileA(path,GENERIC_READ,0u,NULL,OPEN_EXISTING,
                  FILE_ATTRIBUTE_NORMAL,NULL);
 assert(lock!=INVALID_HANDLE_VALUE);
 assert(NU_BubbleWalletRecordHit(&loaded,&next,900u,99u,&event));
 assert(!NU_WalletStoreSave(path,&next));
 assert(CloseHandle(lock));
 assert(NU_WalletStoreLoad(path,&loaded)==1);
 assert(loaded.xp==52u && loaded.wave_hits==3u);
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
 assert(DeleteFileA(path));
 assert(RemoveDirectoryA(temporary));
 puts("N.U Win32 Wallet store atomicity and recovery tests passed");
 return 0;
}
