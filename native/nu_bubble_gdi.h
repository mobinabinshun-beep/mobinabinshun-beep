#ifndef NU_BUBBLE_GDI_H
#define NU_BUBBLE_GDI_H
#include <windows.h>
#include "nu_gen1_game.h"
void NU_BubbleGDI_Draw(HDC dc, const RECT *area,
                       const NU_G1GameSnapshot *game);
#endif
