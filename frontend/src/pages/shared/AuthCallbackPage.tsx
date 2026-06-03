import React from 'react'
import { Card, Typography } from 'antd'
import { useSearchParams } from 'react-router-dom'

import { useAuthStore } from '../../store/auth'

/**
 * SSO 回调页（占位）
 * - 真实实现应：读取 code/state → 调用后端 /api/auth/sso/callback → 保存 token → 跳转
 */
export function AuthCallbackPage() {
  const [sp] = useSearchParams()
  const { setToken } = useAuthStore()

  const code = sp.get('code')
  const state = sp.get('state')

  return (
    <Card title="登录回调（占位）">
      <Typography.Paragraph>
        已收到参数：code={String(code)}，state={String(state)}
      </Typography.Paragraph>
      <Typography.Paragraph type="secondary">
        骨架阶段：不调用后端，仅展示参数，并模拟写入 token。
      </Typography.Paragraph>
      <Typography.Link onClick={() => setToken('todo-token')}>写入假 token</Typography.Link>
    </Card>
  )
}

