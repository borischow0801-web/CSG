import React from 'react'
import { Navigate, createBrowserRouter } from 'react-router-dom'

import { AdminLayout } from './layouts/AdminLayout'
import { MobileLayout } from './layouts/MobileLayout'
import { AdminApplicationsPage } from './pages/admin/AdminApplicationsPage'
import { AdminApplicationDetailPage } from './pages/admin/AdminApplicationDetailPage'
import { AdminDashboardPage } from './pages/admin/AdminDashboardPage'
import { MobileApplyPage } from './pages/mobile/MobileApplyPage'
import { MobileHomePage } from './pages/mobile/MobileHomePage'
import { MobileStatusPage } from './pages/mobile/MobileStatusPage'
import { AuthCallbackPage } from './pages/shared/AuthCallbackPage'
import { NotFoundPage } from './pages/shared/NotFoundPage'
import { RouteGuard } from './router/RouteGuard'

export const router = createBrowserRouter([
  {
    path: '/',
    element: <Navigate to="/mobile" replace />,
  },
  {
    path: '/auth/callback',
    element: <AuthCallbackPage />,
  },
  {
    path: '/mobile',
    element: (
      <RouteGuard area="mobile">
        <MobileLayout />
      </RouteGuard>
    ),
    children: [
      { index: true, element: <MobileHomePage /> },
      { path: 'apply', element: <MobileApplyPage /> },
      { path: 'status', element: <MobileStatusPage /> },
    ],
  },
  {
    path: '/admin',
    element: (
      <RouteGuard area="admin">
        <AdminLayout />
      </RouteGuard>
    ),
    children: [
      { index: true, element: <AdminDashboardPage /> },
      { path: 'applications', element: <AdminApplicationsPage /> },
      { path: 'applications/:id', element: <AdminApplicationDetailPage /> },
    ],
  },
  { path: '*', element: <NotFoundPage /> },
])

