import React from 'react'
import { Card } from 'antd-mobile'
import { Link } from 'react-router-dom'

export function MobileHomePage() {
  return (
    <div style={{ padding: 12 }}>
      <Card title="申报端（占位）">
        <div>这里将展示申报入口与提示信息。</div>
        <div style={{ marginTop: 8 }}>
          <Link to="/mobile/apply">去申报</Link> | <Link to="/mobile/status">查看进度</Link>
        </div>
      </Card>
    </div>
  )
}

