import React from 'react'

import { useAuthStore } from '../store/auth'

type Props = {
  area: 'mobile' | 'admin'
  children: React.ReactNode
}

/**
 * 路由级权限控制（skills/frontend/05-auth-frontend.md）
 * - 骨架阶段仅区分 mobile/admin 入口与登录态
 * - 实际实现可扩展角色、Casbin 权限点映射等
 */
export function RouteGuard({ area, children }: Props) {
  const { isAuthed } = useAuthStore()

  // 骨架阶段：只展示占位，不做强制跳转；后续接入 SSO 后再启用
  void area
  void isAuthed

  return <>{children}</>
}

