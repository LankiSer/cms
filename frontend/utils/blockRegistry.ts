
import MainBanner from '~/components/blocks/mainbanner-block/Render.vue'

export const blockRegistry: Record<string, any> = {
  'mainbanner-block/render': MainBanner,
}

export function resolveBlock(name: string) {
  return blockRegistry[name] || null
}
