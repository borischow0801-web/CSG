import React from 'react'
import { NavBar, TabBar } from 'antd-mobile'
import { Outlet, useLocation, useNavigate } from 'react-router-dom'

const tabs = [
  { key: '/mobile', title: '首页' },
  { key: '/mobile/apply', title: '申报' },
  { key: '/mobile/status', title: '进度' },
]

export function MobileLayout() {
  const location = useLocation()
  const navigate = useNavigate()

  return (
    <div className="csg-mobile">
      <NavBar back={null}>初升高申报</NavBar>
      <div className="csg-mobile__content">
        <Outlet />
      </div>
      <TabBar activeKey={location.pathname} onChange={(key) => navigate(key)}>
        {tabs.map((t) => (
          <TabBar.Item key={t.key} title={t.title} />
        ))}
      </TabBar>
    </div>
  )
}

