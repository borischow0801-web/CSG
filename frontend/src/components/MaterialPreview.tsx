import React from 'react'

type Props = {
  url: string
  type: 'pdf' | 'image'
  watermark?: {
    viewer?: string
    time?: string
    role?: string
    applicationNo?: string
  }
}

/**
 * 材料预览组件（skills/frontend/04-material-preview.md）
 * - 支持 PDF / 图片
 * - 使用 iframe 或 viewer
 * - 预留水印参数（骨架阶段不渲染真实水印）
 */
export function MaterialPreview({ url, type, watermark }: Props) {
  void watermark
  if (type === 'pdf') {
    return <iframe title="pdf" src={url} style={{ width: '100%', height: 600, border: 0 }} />
  }
  return <img alt="material" src={url} style={{ maxWidth: '100%', height: 'auto' }} />
}

