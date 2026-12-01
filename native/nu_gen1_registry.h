#ifndef NU_GEN1_REGISTRY_H
#define NU_GEN1_REGISTRY_H
#include "nu_gen1_game.h"
#include "nu_manifest.h"
const NU_G1GameAdapter *NU_G1FindGame(const char *game_id);
/* Metadata binding only; caller must complete NU_ManifestVerify before activation. */
const NU_G1GameAdapter *NU_G1ResolveManifest(const NU_Manifest *manifest);
#endif
