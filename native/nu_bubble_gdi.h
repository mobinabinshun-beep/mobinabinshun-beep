#ifndef NU_BUBBLE_GDI_H
#define NU_BUBBLE_GDI_H
#include <windows.h>
#include "nu_bubble_hunt.h"
void NU_BubbleGDI_Draw(HDC dc, const RECT *area,
                       const NU_BubbleHunt *game);
#endif
