#include "nu_bubble_gdi.h"

void NU_BubbleGDI_Draw(HDC dc, const RECT *area,
                       const NU_G1GameSnapshot *game) {
 HBRUSH field_brush, bubble_brush, shine_brush;
 HPEN field_pen, bubble_pen, shine_pen;
 HGDIOBJ old_brush, old_pen;
 RECT r;
 char line[160];
 unsigned int i, active_count = 0u, display_hits;
 int width, height;
 if (!dc || !area || !game) return;
 r = *area; width = r.right - r.left; height = r.bottom - r.top;
 if (width <= 0 || height <= 0) return;
 field_brush = CreateSolidBrush(RGB(7, 16, 29));
 field_pen = CreatePen(PS_SOLID, 1, RGB(68, 105, 132));
 bubble_brush = CreateSolidBrush(RGB(40, 100, 140));
 bubble_pen = CreatePen(PS_SOLID, 2, RGB(255, 202, 111));
 shine_brush = CreateSolidBrush(RGB(220, 245, 255));
 shine_pen = CreatePen(PS_SOLID, 1, RGB(220, 245, 255));
 if (!field_brush || !field_pen || !bubble_brush || !bubble_pen ||
     !shine_brush || !shine_pen) {
  if (field_brush) DeleteObject(field_brush);
  if (field_pen) DeleteObject(field_pen);
  if (bubble_brush) DeleteObject(bubble_brush);
  if (bubble_pen) DeleteObject(bubble_pen);
  if (shine_brush) DeleteObject(shine_brush);
  if (shine_pen) DeleteObject(shine_pen);
  return;
 }
 old_brush = SelectObject(dc, field_brush);
 old_pen = SelectObject(dc, field_pen);
 Rectangle(dc, r.left, r.top, r.right, r.bottom);
 SelectObject(dc, bubble_brush); SelectObject(dc, bubble_pen);
 for (i = 0u; i < game->target_count && i < NU_G1_GAME_MAX_TARGETS; ++i) {
  const NU_G1RenderTarget *t = &game->targets[i];
  int x, y, radius;
  if (!t->active) continue;
  ++active_count;
  x = r.left + (int)((long)t->x * width / 640L);
  y = r.top + (int)((long)t->y * height / 360L);
  radius = (int)((long)t->radius * width / 640L);
  if (radius < 8) radius = 8;
  Ellipse(dc, x-radius, y-radius, x+radius, y+radius);
  SelectObject(dc, shine_brush); SelectObject(dc, shine_pen);
  Ellipse(dc, x-radius/2, y-radius/2, x-radius/5, y-radius/5);
  SelectObject(dc, bubble_brush); SelectObject(dc, bubble_pen);
 }
 display_hits = (active_count == 0u && game->wave_number > 1u) ? 10u : (unsigned int)game->successful_hits;
 SetBkMode(dc, TRANSPARENT); SetTextColor(dc, RGB(235, 244, 250));
 wsprintfA(line, "BUBBLE HUNT  |  WAVE %lu  |  HITS %u/10  |  XP %lu  |  HP %u/10  |  TARGETS %u",
  (unsigned long)game->wave_number,
  display_hits,
  (unsigned long)game->xp_earned,
  (unsigned int)game->hp, active_count);
 TextOutA(dc, r.left+8, r.top+8, line, lstrlenA(line));
 SelectObject(dc, old_brush); SelectObject(dc, old_pen);
 DeleteObject(field_brush); DeleteObject(field_pen);
 DeleteObject(bubble_brush); DeleteObject(bubble_pen);
 DeleteObject(shine_brush); DeleteObject(shine_pen);
}
