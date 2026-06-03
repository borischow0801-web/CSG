import React from 'react'
import { Button, Card, Space, Timeline, Typography } from 'antd'
import { useParams } from 'react-router-dom'

// skills/frontend/03-admin-review-ui.md：详情页展示校验步骤时间轴 + 预留按钮（占位）
export function AdminApplicationDetailPage() {
  const { id } = useParams()

  return (
    <Card
      title={`申请单详情（占位）#${id}`}
      extra={
        <Space>
          <Button>调整学区（占位）</Button>
          <Button type="primary">升级复核（占位）</Button>
        </Space>
      }
    >
      <Typography.Paragraph>
        这里将展示申请单关键信息、材料入口、校验步骤详情等。
      </Typography.Paragraph>
      <Typography.Title level={5}>校验步骤时间轴（占位）</Typography.Title>
      <Timeline
        items={[
          { children: '户籍校验：PENDING' },
          { children: '房产校验：PENDING' },
          { children: '学区匹配：PENDING' },
        ]}
      />
    </Card>
  )
}

