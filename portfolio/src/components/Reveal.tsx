"use client";

import { motion, useReducedMotion } from "motion/react";
import type { ReactNode } from "react";

type Props = {
  children: ReactNode;
  /** 같은 그룹 안에서 순서대로 나타나게 할 때 인덱스를 넘깁니다. */
  index?: number;
  className?: string;
};

/**
 * 스크롤로 섹션에 도달했을 때 한 번만 올라오며 나타납니다.
 * 읽는 순서를 만들어 주는 용도이며, 그 이상의 움직임은 넣지 않습니다.
 */
export function Reveal({ children, index = 0, className }: Props) {
  const reduce = useReducedMotion();

  return (
    <motion.div
      className={className}
      initial={reduce ? false : { opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, amount: 0.25 }}
      transition={{
        duration: 0.55,
        delay: reduce ? 0 : index * 0.07,
        ease: [0.16, 1, 0.3, 1],
      }}
    >
      {children}
    </motion.div>
  );
}
