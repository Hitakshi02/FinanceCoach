"use client"
import { useState } from "react"
import { propose, approve, executeAction } from "@/lib/api"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"

export default function AlertRow({ a }: { a: any }) {
  const [loading, setLoading] = useState<string | null>(null)

  const run = async (kind: "propose" | "approve" | "execute") => {
    setLoading(kind)
    try {
      if (kind === "propose") await propose(a.id)
      if (kind === "approve") await approve(a.id)
      if (kind === "execute") await executeAction(a.id)
      window.location.reload()
    } finally {
      setLoading(null)
    }
  }

  const details = (() => {
    try {
      const d = JSON.parse(a.details)
      return `$${d.actual?.toLocaleString()} vs $${d.allocated?.toLocaleString()}`
    } catch {
      return a.details
    }
  })()

  const getStatusIcon = (status: string) => {
    switch (status) {
      case "executed":
        return "✓"
      case "approved":
        return "↗"
      default:
        return "⚠"
    }
  }

  const getStatusVariant = (status: string) => {
    switch (status) {
      case "executed":
        return "default"
      case "approved":
        return "secondary"
      default:
        return "destructive"
    }
  }

  return (
    <tr className="border-b border-border hover:bg-muted/50 transition-colors">
      <td className="p-4 font-medium text-foreground">{a.department}</td>
      <td className="p-4 text-muted-foreground">{a.category}</td>
      <td className="p-4 text-muted-foreground">{a.period}</td>
      <td className="p-4 font-mono text-sm font-medium">{details}</td>
      <td className="p-4">
        <Badge variant={getStatusVariant(a.status)} className="flex items-center gap-1 w-fit">
          <span>{getStatusIcon(a.status)}</span>
          {a.status}
        </Badge>
      </td>
      <td className="p-4">
        <div className="flex gap-2">
          <Button variant="outline" size="sm" disabled={!!loading} onClick={() => run("propose")} className="text-xs">
            {loading === "propose" ? "..." : "Propose"}
          </Button>
          <Button variant="default" size="sm" disabled={!!loading} onClick={() => run("approve")} className="text-xs">
            {loading === "approve" ? "..." : "Approve"}
          </Button>
          <Button
            variant="destructive"
            size="sm"
            disabled={!!loading}
            onClick={() => run("execute")}
            className="text-xs"
          >
            {loading === "execute" ? "..." : "Execute"}
          </Button>
        </div>
      </td>
    </tr>
  )
}
