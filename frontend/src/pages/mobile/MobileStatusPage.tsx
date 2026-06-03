import React from 'react'
import { Card, List } from 'antd-mobile'

export function MobileStatusPage() {
  return (
    <div style={{ padding: 12 }}>
      <Card title="进度查看（占位）">
        <List>
          <List.Item description="SUBMITTED / VALIDATING / ...">当前状态</List.Item>
          <List.Item description="后续将展示校验步骤时间轴摘要">校验步骤</List.Item>
        </List>
      </Card>
    </div>
  )
}

