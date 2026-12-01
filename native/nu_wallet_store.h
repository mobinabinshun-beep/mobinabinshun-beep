#ifndef NU_WALLET_STORE_H
#define NU_WALLET_STORE_H
#include <stddef.h>
#include "nu_bubble_wallet.h"
/* Win32 per-user store under %APPDATA%\\N.U\\Save; never inside install root. */
int NU_WalletStorePath(char *output, size_t capacity);
/* Returns 1=loaded, 0=not found, -1=invalid or I/O failure. */
int NU_WalletStoreLoad(const char *path, NU_BubbleWallet *wallet);
/* Writes NUDb/1 to a sibling temporary file, flushes, then replaces atomically. */
int NU_WalletStoreSave(const char *path, const NU_BubbleWallet *wallet);
#endif
