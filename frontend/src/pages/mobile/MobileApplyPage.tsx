import React, { useMemo } from 'react'
import { Button, Card, Divider, Radio, Toast } from 'antd-mobile'
import { useForm } from 'react-hook-form'
import { z } from 'zod'

// skills/frontend/02-mobile-apply-flow.md：三选一（户籍/房产/学校），React Hook Form + Zod，支持草稿保存（占位）
const schema = z.object({
  applyType: z.enum(['hukou', 'estate', 'school']),
})

type FormValues = z.infer<typeof schema>

export function MobileApplyPage() {
  const defaultValues = useMemo<FormValues>(() => ({ applyType: 'hukou' }), [])
  const { watch, setValue } = useForm<FormValues>({ defaultValues })

  const applyType = watch('applyType')
  void schema

  return (
    <div style={{ padding: 12 }}>
      <Card title="申报表单（占位）">
        <div>请选择申报依据：</div>
        <Divider />
        <Radio.Group value={applyType} onChange={(v) => setValue('applyType', v as FormValues['applyType'])}>
          <Radio value="hukou">户籍</Radio>
          <Radio value="estate">房产</Radio>
          <Radio value="school">学校</Radio>
        </Radio.Group>
        <Divider />
        <Button
          block
          color="primary"
          onClick={() => {
            Toast.show({ content: '草稿保存（占位）' })
          }}
        >
          保存草稿
        </Button>
      </Card>
    </div>
  )
}

