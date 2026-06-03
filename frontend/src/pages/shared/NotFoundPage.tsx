import React from 'react'
import { Card } from 'antd'
import { Link } from 'react-router-dom'

export function NotFoundPage() {
  return (
    <Card title="404">
      页面不存在。返回 <Link to="/mobile">移动端</Link> 或 <Link to="/admin">审批端</Link>
    </Card>
  )
}

