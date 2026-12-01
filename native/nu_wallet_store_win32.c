#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <string.h>
#include "nu_wallet_store.h"
#include "nu_data_bundle.h"

static int wallet_store_directory(const char *path) {
 DWORD attributes;
 if (CreateDirectoryA(path,NULL)) return 1;
 if (GetLastError()!=ERROR_ALREADY_EXISTS) return 0;
 attributes=GetFileAttributesA(path);
 if (attributes==INVALID_FILE_ATTRIBUTES ||
     !(attributes&FILE_ATTRIBUTE_DIRECTORY) ||
     (attributes&FILE_ATTRIBUTE_REPARSE_POINT)) return 0;
 return 1;
}
int NU_WalletStorePath(char *output, size_t capacity) {
 char appdata[MAX_PATH],directory[MAX_PATH];
 DWORD length;
 if (!output || capacity==0u || capacity>(size_t)MAX_PATH) return 0;
 length=GetEnvironmentVariableA("APPDATA",appdata,MAX_PATH);
 if (!length || length>=MAX_PATH) return 0;
 if ((size_t)length+5u>=MAX_PATH) return 0;
 lstrcpyA(directory,appdata); lstrcatA(directory,"\\N.U");
 if (!wallet_store_directory(directory)) return 0;
 if ((size_t)lstrlenA(directory)+6u>=MAX_PATH) return 0;
 lstrcatA(directory,"\\Save");
 if (!wallet_store_directory(directory)) return 0;
 if ((size_t)lstrlenA(directory)+14u>=capacity) return 0;
 lstrcpyA(output,directory); lstrcatA(output,"\\profile.nudb");
 return 1;
}
int NU_WalletStoreLoad(const char *path, NU_BubbleWallet *wallet) {
 HANDLE file; DWORD high=0u,size,read_bytes=0u,attributes; BY_HANDLE_FILE_INFORMATION info; uint8_t bytes[4096];
 NU_BundleView view; size_t i; int found=0;
 if (!path || !wallet) return -1;
 attributes=GetFileAttributesA(path);
 if (attributes==INVALID_FILE_ATTRIBUTES) {
  DWORD error=GetLastError();
  return (error==ERROR_FILE_NOT_FOUND || error==ERROR_PATH_NOT_FOUND)?0:-1;
 }
 if (attributes&(FILE_ATTRIBUTE_DIRECTORY|FILE_ATTRIBUTE_REPARSE_POINT)) return -1;
 file=CreateFileA(path,GENERIC_READ,FILE_SHARE_READ,NULL,OPEN_EXISTING,
                  FILE_ATTRIBUTE_NORMAL|FILE_FLAG_OPEN_REPARSE_POINT,NULL);
 if (file==INVALID_HANDLE_VALUE) {
  DWORD error=GetLastError();
  return (error==ERROR_FILE_NOT_FOUND || error==ERROR_PATH_NOT_FOUND)?0:-1;
 }
 if (!GetFileInformationByHandle(file,&info) ||
     (info.dwFileAttributes&(FILE_ATTRIBUTE_DIRECTORY|FILE_ATTRIBUTE_REPARSE_POINT))) {
  CloseHandle(file); return -1;
 }
 size=GetFileSize(file,&high);
 if (high!=0u || size<NU_BUNDLE_HEADER_SIZE || size>(DWORD)sizeof(bytes)) {
  CloseHandle(file); return -1;
 }
 if (!ReadFile(file,bytes,size,&read_bytes,NULL) || read_bytes!=size) {
  CloseHandle(file); return -1;
 }
 CloseHandle(file);
 if (!NU_BundleParse(bytes,(size_t)size,&view)) return -1;
 for (i=0u;i<view.count;++i) {
  NU_BundleEntry *entry=&view.entries[i];
  if (entry->data_class==NU_BUNDLE_WALLET &&
      lstrcmpA(entry->id,"wallet.shared")==0) {
   if (entry->schema_major!=1u || entry->schema_minor!=0u) return -1;
   if (!NU_BubbleWalletDecode(entry->data,(size_t)entry->size,wallet)) return -1;
   if (entry->size==NU_BUBBLE_WALLET_DISK_SIZE_V1 &&
       !NU_WalletStoreSave(path,wallet)) return -1;
   found=1;
  }
 }
 return found?1:-1;
}
int NU_WalletStoreSave(const char *path, const NU_BubbleWallet *wallet) {
 uint8_t wallet_bytes[NU_BUBBLE_WALLET_DISK_SIZE],bundle_bytes[4096];
 NU_BundleEntry entry; size_t wallet_size,bundle_size,path_length;
 char temporary[MAX_PATH]; HANDLE file; DWORD written=0u,attributes; int ok=0;
 if (!path || !wallet) return 0;
 wallet_size=NU_BubbleWalletEncode(wallet,wallet_bytes,sizeof(wallet_bytes));
 if (!wallet_size) return 0;
 ZeroMemory(&entry,sizeof(entry)); entry.data_class=NU_BUNDLE_WALLET;
 entry.schema_major=1u; entry.schema_minor=0u;
 lstrcpyA(entry.id,"wallet.shared"); entry.data=wallet_bytes;
 entry.size=(uint32_t)wallet_size;
 bundle_size=NU_BundleBuild(&entry,1u,bundle_bytes,sizeof(bundle_bytes));
 if (!bundle_size) return 0;
 attributes=GetFileAttributesA(path);
 if (attributes!=INVALID_FILE_ATTRIBUTES) {
  if (attributes&(FILE_ATTRIBUTE_DIRECTORY|FILE_ATTRIBUTE_REPARSE_POINT)) return 0;
 } else {
  DWORD error=GetLastError();
  if (error!=ERROR_FILE_NOT_FOUND && error!=ERROR_PATH_NOT_FOUND) return 0;
 }
 path_length=(size_t)lstrlenA(path);
 if (path_length+32u>=sizeof(temporary)) return 0;
 wsprintfA(temporary,"%s.%08lX.%08lX.tmp",path,
           (unsigned long)GetCurrentProcessId(),(unsigned long)GetTickCount());
 file=CreateFileA(temporary,GENERIC_WRITE,0,NULL,CREATE_NEW,
                  FILE_ATTRIBUTE_TEMPORARY,NULL);
 if (file==INVALID_HANDLE_VALUE) return 0;
 if (WriteFile(file,bundle_bytes,(DWORD)bundle_size,&written,NULL) &&
     written==(DWORD)bundle_size && FlushFileBuffers(file)) ok=1;
 if (!CloseHandle(file)) ok=0;
 if (ok && MoveFileExA(temporary,path,
       MOVEFILE_REPLACE_EXISTING|MOVEFILE_WRITE_THROUGH)) return 1;
 DeleteFileA(temporary); return 0;
}
