import React from 'react'
import { Button, Card, Select, Space, Table, Tag, Typography } from 'antd'
import type { ColumnsType } from 'antd/es/table'
import { Link } from 'react-router-dom'

// skills/frontend/03-admin-review-ui.md：Ant Design Table + 状态筛选（占位）
type Row = {
  id: number
  year: number
  status: string
}

const data: Row[] = [
  { id: 1, year: 2026, status: 'SUBMITTED' },
  { id: 2, year: 2026, status: 'VALIDATING' },
]

const columns: ColumnsType<Row> = [
  { title: 'ID', dataIndex: 'id' },
  { title: '年度', dataIndex: 'year' },
  {
    title: '状态',
    dataIndex: 'status',
    render: (v: string) => <Tag>{v}</Tag>,
  },
  {
    title: '操作',
    dataIndex: 'id',
    render: (id: number) => <Link to={`/admin/applications/${id}`}>查看</Link>,
  },
]

export function AdminApplicationsPage() {
  return (
    <Card
      title="申请单列表（占位）"
      extra={
        <Space>
          <Select
            placeholder="状态筛选"
            style={{ width: 180 }}
            options={[
              { value: 'DRAFT', label: 'DRAFT' },
              { value: 'SUBMITTED', label: 'SUBMITTED' },
              { value: 'VALIDATING', label: 'VALIDATING' },
              { value: 'NEED_MATERIAL', label: 'NEED_MATERIAL' },
              { value: 'APPROVED', label: 'APPROVED' },
              { value: 'REJECTED', label: 'REJECTED' },
              { value: 'ARCHIVED', label: 'ARCHIVED' },
            ]}
          />
          <Button>刷新</Button>
        </Space>
      }
    >
      <Typography.Paragraph type="secondary">
        列表数据目前为前端假数据；后续对接 /api/applications。
      </Typography.Paragraph>
      <Table<Row> rowKey="id" columns={columns} dataSource={data} pagination={false} />
    </Card>
  )
}

