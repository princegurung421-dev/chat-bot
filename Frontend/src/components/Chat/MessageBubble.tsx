import { Message } from '@/lib/types';
import PackageCard from '../Package/PackageCard';
import styles from './MessageBubble.module.css';
import { motion } from 'framer-motion';

interface MessageBubbleProps {
    message: Message;
}

export default function MessageBubble({ message }: MessageBubbleProps) {
    const isUser = message.role === 'user';

    return (
        <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className={`${styles.bubbleContainer} ${isUser ? styles.user : styles.assistant}`}
        >
            {message.content && (
                <div className={styles.textBubble}>
                    {message.content}
                </div>
            )}

            {message.packages && message.packages.length > 0 && (
                <div className={styles.packagesContainer}>
                    {message.packages.map((pkg, i) => (
                        <PackageCard key={i} pkg={pkg} />
                    ))}
                </div>
            )}
        </motion.div>
    );
}
