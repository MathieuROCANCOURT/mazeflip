# Mazeflip
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import pygame

from classes.settings import DIMENSIONS_ECRAN


class Camera(pygame.sprite.LayeredUpdates):
    """Met à jour les frames en fonction de la position du joueur"""

    def __init__(self, target, ia, world_size):
        super().__init__()
        self.target = target
        self.ia = ia
        self.cam = pygame.Vector2(0, 0)
        self.world_size = world_size
        if self.target:
            self.add(target)
        if self.ia:
            self.add(ia)

    def update(self, *args):
        super().update(*args)
        if self.target:
            x = -self.target.rect.center[0] + DIMENSIONS_ECRAN.width / 2
            y = -self.target.rect.center[1] + DIMENSIONS_ECRAN.height / 2
            self.cam += (pygame.Vector2((x, y)) - self.cam) * 0.05
            self.cam.x = max(-(self.world_size.width - DIMENSIONS_ECRAN.width), min(0, self.cam.x))
            self.cam.y = max(-(self.world_size.height - DIMENSIONS_ECRAN.height), min(0, self.cam.y))

    def draw(self, surface):
        spritedict = self.spritedict
        surface_blit = surface.blit
        dirty = self.lostsprites
        self.lostsprites = []
        dirty_append = dirty.append
        init_rect = self._init_rect
        for spr in self.sprites():
            rec = spritedict[spr]
            newrect = surface_blit(spr.image, spr.rect.move(self.cam))
            if rec is init_rect:
                dirty_append(newrect)
            else:
                if newrect.colliderect(rec):
                    dirty_append(newrect.union(rec))
                else:
                    dirty_append(newrect)
                    dirty_append(rec)
            spritedict[spr] = newrect
        return dirty
